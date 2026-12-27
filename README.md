# CampusMind AI
### Local AI-Powered Academic Document Assistant

## Project Overview
CampusMind AI is a privacy-focused question-answering assistant that allows users to ask questions about academic PDF documents.

It runs locally on the user's computer using an open-source language model through Ollama. It retrieves relevant passages from the uploaded PDF and generates answers based on the document.

## Key Features
- Upload academic PDF documents.
- Extract text and page numbers using PyMuPDF.
- Retrieve relevant passages using BM25-style keyword ranking.
- Generate answers using a local Qwen 2.5 1.5B model.
- Display source page references.
- Avoid answering questions when information is unavailable.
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

## System Requirements
- Windows/Linux/macOS
- Python 3.10 or later (tested with Python 3.14.3)
- Ollama installed
- 8 GB RAM recommended
- Qwen 2.5 1.5B model

## How to Run

1. Clone or download this repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install streamlit pymupdf requests pandas openpyxl psutil


4. Download the model:
ollama pull qwen2.5:1.5b


5. Start Ollama.
6. Run the application:
python -m streamlit run app.py


7. Upload a PDF and ask questions.
Evaluation
The initial system was tested with 25 questions:
- 20 answerable questions.
- 5 unanswerable questions.
- Initial answerable-question accuracy: 75%.
- Initial overall correct handling: 80%.
- Unanswerable-question refusal accuracy: 100%.
A BM25-style retrieval method was introduced and evaluated on a five-question sample. Results are documented in CampusMind_AI_Evaluation.xlsx.
Privacy
The application uses a locally running language model. Uploaded PDF text is processed locally by the application and sent to the local Ollama service for answer generation.

Limitations
- Answer quality depends on PDF text extraction and retrieval.
- Complex tables and scanned PDFs may not be handled accurately.
- The model may produce incomplete answers.
- Evaluation results are based on manual assessment.

AI Usage Disclosure
AI assistance was used during development for code guidance, debugging, documentation, and evaluation planning. The implementation was tested locally and the results were manually reviewed.


