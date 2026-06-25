```markdown
# AI Document Summarizer

An AI-powered web application that summarizes large PDF documents using Natural Language Processing (NLP) and transformer models. This tool allows users to upload long research papers, reports, or documents and automatically generate concise summaries.

---

## Overview

Reading large documents such as research papers or legal reports can be time-consuming. This project uses modern NLP techniques to extract text from PDF files and generate meaningful summaries automatically.

The system processes large documents by splitting them into smaller chunks before applying a transformer-based summarization model.

---

## Features

- Upload large PDF documents
- Automatic text extraction from PDF
- AI-generated summaries
- Handles large files (100+ pages)
- Progress tracking during summarization
- Clean web interface

---

## Tech Stack

- Python
- Streamlit
- Hugging Face Transformers
- PyTorch
- PyPDF2
- Natural Language Processing (NLP)

---

## Run

Create and activate a virtual environment, install requirements, then run:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## UI overview

- Sidebar: tuning controls for `chunk_size`, `max_length`, `min_length`, `num_beams`, and `do_sample`.
- Main area: improved header, numbered summary cards, keywords, reading time, and a raw summary expander.

Tip: the first run may download model weights (large). Increase `num_beams` for higher-quality output but expect slower generation.

```
# AI Document Summarizer

An AI-powered web application that summarizes large PDF documents using Natural Language Processing (NLP) and transformer models. This tool allows users to upload long research papers, reports, or documents and automatically generate concise summaries.

---

## Overview

Reading large documents such as research papers or legal reports can be time-consuming. This project uses modern NLP techniques to extract text from PDF files and generate meaningful summaries automatically.

The system processes large documents by splitting them into smaller chunks before applying a transformer-based summarization model.

---

## Features

- Upload large PDF documents
- Automatic text extraction from PDF
- AI-generated summaries
- Handles large files (100+ pages)
- Progress tracking during summarization
- Clean web interface

---

## Tech Stack

- Python
- Streamlit
- Hugging Face Transformers
- PyTorch
- pdfplumber
- Natural Language Processing (NLP)

---


