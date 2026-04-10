import streamlit as st
import pdfplumber
from transformers import pipeline

st.title("📄 AI PDF Summarizer")

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

@st.cache_resource
def load_model():
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    return summarizer

summarizer = load_model()

def extract_text_from_pdf(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def split_text(text, chunk_size=1000):
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])
    return chunks


if uploaded_file is not None:

    st.write("Extracting text from PDF...")

    text = extract_text_from_pdf(uploaded_file)

    if len(text) == 0:
        st.error("❌ No text detected. This PDF may be scanned images.")
    else:
        st.write(f"✅ Extracted {len(text)} characters")

        chunks = split_text(text)

        st.write(f"📦 Split into {len(chunks)} chunks")

        summaries = []

        progress = st.progress(0)

        for i, chunk in enumerate(chunks):

            result = summarizer(
                chunk,
                max_length=120,
                min_length=30,
                do_sample=False
            )

            summaries.append(result[0]['summary_text'])

            progress.progress((i + 1) / len(chunks))

        final_summary = " ".join(summaries)

        st.subheader("🧠 Final Summary")

        st.write(final_summary)