import streamlit as st
from modules.pdf_extractor import extract_text_from_pdf
from modules.summarizer import load_summarizer, generate_summary
from modules.reading_time import estimate_reading_time
from modules.keywords import extract_keywords

st.set_page_config(page_title="AI PDF Summarizer", layout="wide")

# --- Simple CSS to improve look-and-feel ---
st.markdown(
    """
    <style>
    .app-header {display:flex; align-items:center; gap:16px}
    .card {background: #ffffff; padding: 16px; border-radius: 8px; box-shadow: 0 2px 6px rgba(0,0,0,0.08);}
    .muted {color:#6c757d}
    .title-lg {font-size:24px; font-weight:700}
    /* hide file-uploader preview thumbnails (prevent broken-image icon) */
    div[data-testid="stFileUploader"] img { display: none !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.container():
    left, right = st.columns([4, 1])
    with left:
        st.markdown('<div class="app-header"><div class="title-lg">📄 AI PDF Summarizer</div></div>', unsafe_allow_html=True)
        st.markdown("---")
        st.write("Upload a PDF and create a concise, numbered AI summary. Use the sidebar to tune generation settings.")
    with right:
        # logo removed per user request
        pass

# Sidebar controls
st.sidebar.header("Settings")
chunk_size = st.sidebar.slider("Chunk size (characters)", 400, 3000, 800, step=100)
max_length = st.sidebar.slider("Max summary length (tokens)", 50, 1200, 200, step=10)
min_length = st.sidebar.slider("Min summary length (tokens)", 10, 400, 50, step=5)
num_beams = st.sidebar.slider("Beam search size", 1, 8, 4)
do_sample = st.sidebar.checkbox("Use sampling (do_sample)", value=False)
auto_start = st.sidebar.checkbox("Auto-start summarization on upload", value=False)

st.sidebar.markdown("---")
st.sidebar.markdown("**Tips:** Increase `chunk_size` for longer context, raise `num_beams` for quality.")

uploaded_file = st.sidebar.file_uploader("Upload a PDF file", type="pdf")


@st.cache_resource
def get_summarizer():
    return load_summarizer()


def split_text(text, chunk_size=800):
    return [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]


def render_summary_cards(parts):
    for i, p in enumerate(parts):
        st.markdown(f"<div class='card'><b>Part {i+1}</b><p class='muted'>{p}</p></div>", unsafe_allow_html=True)


if uploaded_file is not None:
    with st.spinner("Extracting text from PDF..."):
        text = extract_text_from_pdf(uploaded_file)

    if not text.strip():
        st.error("❌ No text detected. This PDF may be scanned or not text-searchable.")
    else:
        st.success(f"✅ Extracted {len(text)} characters from uploaded PDF")
        chunks = split_text(text, chunk_size=chunk_size)
        st.info(f"📦 Split the document into {len(chunks)} chunk(s) for summarization.")

        do_run = auto_start or st.button("Generate summary")

        if do_run:
            summarizer = get_summarizer()
            summary_parts = []
            progress = st.progress(0)

            for idx, chunk in enumerate(chunks):
                summary = generate_summary(
                    summarizer,
                    chunk,
                    max_length=max_length,
                    min_length=min_length,
                    do_sample=do_sample,
                    num_beams=num_beams,
                )
                summary_parts.append(summary)
                progress.progress((idx + 1) / len(chunks))

            # Clean and format each chunk summary
            cleaned_parts = []
            for part in summary_parts:
                p = (part or "").strip()
                p = " ".join(p.split())
                if p and p[-1] not in ".!?":
                    p = p + "."
                cleaned_parts.append(p)

            # Present summaries as cards
            st.subheader("🧠 Summary")
            render_summary_cards(cleaned_parts)

            # Full combined summary used for reading time and raw view
            final_summary = " ".join([p for p in cleaned_parts if p])

            reading_time = estimate_reading_time(final_summary)
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"⏱️ Estimated reading time: **{reading_time} minutes**")
            with col2:
                keywords = extract_keywords(text, num_keywords=10)
                if keywords:
                    st.subheader("🔑 Keywords")
                    st.write(", ".join([word for word, _ in keywords]))

            with st.expander("Full summary (raw)"):
                st.text_area("Full Summary", value=final_summary, height=300)
