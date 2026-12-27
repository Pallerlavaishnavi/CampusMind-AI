
import streamlit as st
import fitz
import requests
import time
import psutil
import os

st.set_page_config(page_title="CampusMind AI", page_icon="🎓")

st.title("🎓 CampusMind AI")
st.subheader("Private On-Device Academic Assistant")
st.write("Ask questions about your university curriculum.")

def extract_pdf(uploaded_file):
    pdf = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    pages = []

    for page_number, page in enumerate(pdf, start=1):
        text = page.get_text()
        if text.strip():
            pages.append({"page": page_number, "text": text})

    return pages, len(pdf)

def create_chunks(pages, chunk_size=700, overlap=100):
    chunks = []

    for page in pages:
        text = page["text"]
        start = 0

        while start < len(text):
            content = text[start:start + chunk_size]

            if content.strip():
                chunks.append({
                    "text": content,
                    "page": page["page"]
                })

            start += chunk_size - overlap

    return chunks


def retrieve(question, chunks, top_k=4):
    import re
    import math
    from collections import Counter

    stop_words = {
        "the", "is", "are", "was", "were", "a", "an",
        "of", "to", "in", "on", "for", "and", "or",
        "what", "how", "why", "does", "do", "with",
        "by", "this", "that", "it", "their", "they"
    }

    def tokenize(text):
        words = re.findall(r"\b[a-zA-Z]{2,}\b", text.lower())
        return [w for w in words if w not in stop_words]

    query_words = tokenize(question)

    if not query_words or not chunks:
        return []

    documents = [tokenize(chunk["text"]) for chunk in chunks]
    total_docs = len(documents)
    avg_length = sum(map(len, documents)) / max(total_docs, 1)

    doc_freq = Counter()
    for words in documents:
        doc_freq.update(set(words))

    scores = []

    for chunk, words in zip(chunks, documents):
        frequencies = Counter(words)
        score = 0

        for term in query_words:
            tf = frequencies[term]
            if tf == 0:
                continue

            idf = math.log(
                1 + (total_docs - doc_freq[term] + 0.5)
                / (doc_freq[term] + 0.5)
            )

            k1 = 1.5
            b = 0.75
            denominator = tf + k1 * (
                1 - b + b * len(words) / max(avg_length, 1)
            )

            score += idf * (tf * (k1 + 1)) / denominator

        if score > 0:
            scores.append((score, chunk))

    scores.sort(key=lambda item: item[0], reverse=True)

    return [chunk for score, chunk in scores[:top_k]]

def ask_ollama(question, passages):
    context = ""

    for passage in passages:
        context += (
            f"\n[Page {passage['page']}]\n"
            f"{passage['text']}\n"
        )

    prompt = f"""
You are CampusMind AI.

Answer using ONLY the document passages below.
Do not use outside knowledge.
If the answer is missing, say that the document
does not contain enough information.
Never invent facts or page numbers.
Mention the supporting page numbers.

DOCUMENT:
{context}

QUESTION:
{question}

ANSWER:
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:1.5b",
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0}
        },
        timeout=180
    )

    response.raise_for_status()
    return response.json()["response"]

uploaded_file = st.file_uploader(
    "Upload a curriculum PDF (minimum 40 pages)",
    type=["pdf"]
)

if uploaded_file:

    if st.session_state.get("filename") != uploaded_file.name:

        pages, total_pages = extract_pdf(uploaded_file)

        if total_pages < 40:
            st.error("Please upload a PDF containing at least 40 pages.")
            st.stop()

        chunks = create_chunks(pages)

        st.session_state["chunks"] = chunks
        st.session_state["filename"] = uploaded_file.name
        st.session_state["total_pages"] = total_pages

        st.success("PDF processed successfully!")

    st.write("Total pages:", st.session_state["total_pages"])
    st.write("Document passages:", len(st.session_state["chunks"]))

    question = st.text_input("Ask a question about your curriculum")

    if st.button("Get Answer"):

        if not question.strip():
            st.warning("Please enter a question.")

        else:
            passages = retrieve(question, st.session_state["chunks"])

            if not passages:
                st.warning(
                    "No matching information was found in the document."
                )

            else:
                process = psutil.Process(os.getpid())
                memory_before = process.memory_info().rss / (1024 ** 2)

                start = time.perf_counter()

                try:
                    with st.spinner("Generating your answer locally..."):
                        answer = ask_ollama(question, passages)

                    response_time = time.perf_counter() - start
                    memory_after = process.memory_info().rss / (1024 ** 2)

                    st.subheader("🤖 Answer")
                    st.write(answer)

                    st.subheader("📚 Source passages")

                    for passage in passages:
                        with st.expander(f"Page {passage['page']}"):
                            st.write(passage["text"])

                    st.subheader("📊 Performance")

                    col1, col2 = st.columns(2)

                    col1.metric("Response time", f"{response_time:.2f} sec")
                    col2.metric("Process memory", f"{memory_after:.1f} MB")

                except requests.exceptions.ConnectionError:
                    st.error("Ollama is not running. Please start Ollama.")

                except Exception as error:
                    st.error(f"Error: {error}")

else:
    st.info("Upload your academic curriculum PDF to get started.")

st.caption("CampusMind AI | Local AI | Academic Document Assistant")
