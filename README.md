# CampusMind AI
### Local AI-Powered Academic Document Assistant

## Project Overview
CampusMind AI is a privacy-focused question-answering assistant that allows users to ask questions about academic PDF documents.

It runs locally using the open-source Qwen 2.5 1.5B language model through Ollama. It retrieves relevant passages from uploaded PDFs and generates answers based on the document.

## Key Features
- Upload academic PDF documents.
- Extract text and page numbers using PyMuPDF.
- Retrieve relevant passages using BM25-style keyword ranking.
- Generate answers using a local language model.
- Display source page references.
- Refuse questions when information is unavailable.
- Display response time and process memory usage.

## Technology Stack
- Python
- Streamlit
- Ollama
- Qwen 2.5 1.5B
- PyMuPDF
- Requests
- Pandas
- Psutil

## How to Run

1. Install Python and Ollama.
2. Clone this repository.
3. Install dependencies:

```bash
pip install -r requirements.txt

4. Download the model:
ollama pull qwen2.5:1.5b


5. Start Ollama and run:
python -m streamlit run app.py


6. Upload a PDF and ask questions.

Evaluation
The initial system was tested with 25 questions:
- 20 answerable questions.
- 5 unanswerable questions.
- Answerable-question accuracy: 75%.
- Overall correct handling: 80%.
- Unanswerable-question refusal accuracy: 100%.

A BM25-style retrieval method was introduced and tested on a five-question sample. Results are available in CampusMind_AI_Evaluation.xlsx.

Privacy
The application uses a locally running language model. Uploaded PDF text is processed locally and sent to the local Ollama service for answer generation.

Limitations
- Answer quality depends on PDF text extraction and retrieval.
- Complex tables and scanned PDFs may not be handled accurately.
- The model may produce incomplete answers.
- Evaluation results are based on manual assessment.

AI Usage Disclosure
AI assistance was used for code guidance, debugging, documentation, and evaluation planning. The implementation was tested locally and results were manually reviewed.
