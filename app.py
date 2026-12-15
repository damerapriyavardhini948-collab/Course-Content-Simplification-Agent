import streamlit as st
from pypdf import PdfReader
from io import BytesIO
from granite_service import generate_with_granite
from document_processor import extract_pdf_text, split_text

st.set_page_config(page_title="Course Content Simplifier", page_icon="📘", layout="wide")

st.title("📘 Course Content Simplification Agent")
st.caption("AICTE 2026 · Problem Statement No. 19 · Powered by IBM Granite")

with st.sidebar:
    st.header("Learning preferences")
    level = st.selectbox("Choose your level", ["Beginner", "Intermediate", "Advanced"])
    language = st.selectbox("Output language", ["English", "Telugu", "Hindi"])
    st.markdown("---")
    st.markdown("**IBM Granite connection**")
    st.write("Connected" if all(__import__("os").getenv(k) for k in
             ["WATSONX_API_KEY", "WATSONX_PROJECT_ID", "WATSONX_URL"])
             else "Not configured — add credentials to `.env`.")
    st.caption("Never share your API key or upload your .env file to GitHub.")

uploaded = st.file_uploader("Upload course notes (PDF or TXT)", type=["pdf", "txt"])
document_text = ""
if uploaded:
    raw = uploaded.getvalue()
    if uploaded.name.lower().endswith(".pdf"):
        document_text = extract_pdf_text(BytesIO(raw))
    else:
        document_text = raw.decode("utf-8", errors="ignore")
    if not document_text.strip():
        st.warning("No selectable text was found. This version cannot read scanned-image PDFs.")
    else:
        st.success(f"Loaded {uploaded.name} · {len(document_text):,} characters")
        with st.expander("Preview extracted content"):
            st.text(document_text[:5000])

manual_text = st.text_area(
    "Or paste a topic / paragraph here",
    placeholder="Paste your academic notes or a difficult concept...",
    height=160
)
source_text = document_text if document_text.strip() else manual_text.strip()

task = st.radio(
    "What would you like the agent to do?",
    ["Simplify this content", "Summarize", "Create revision questions", "Answer my question"],
    horizontal=True
)
question = ""
if task == "Answer my question":
    question = st.text_input("Enter your question", placeholder="What is supervised learning?")

if st.button("Generate with IBM Granite", type="primary", disabled=not bool(source_text.strip())):
    if task == "Answer my question" and not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Asking IBM Granite..."):
            try:
                result = generate_with_granite(
                    source_text=source_text,
                    task=task,
                    level=level,
                    language=language,
                    question=question
                )
                st.subheader("Agent response")
                st.markdown(result)
                st.download_button(
                    "Download response as TXT",
                    data=result,
                    file_name="simplified_course_content.txt",
                    mime="text/plain"
                )
            except Exception as exc:
                st.error(f"Could not contact IBM Granite: {exc}")
                st.info("Check your .env settings, IBM Cloud region, project ID, API key, and model access.")

with st.expander("How this prototype works"):
    st.markdown("""
    1. The user uploads notes or pastes course content.
    2. The app extracts selectable text from a PDF/TXT file.
    3. The learner chooses a proficiency level and task.
    4. The app sends the selected content and instructions to IBM watsonx.ai.
    5. IBM Granite returns a level-adjusted explanation or study aid.

    **Prototype limitation:** this version passes extracted text as context; it does not yet use a vector database or semantic retrieval.
    """)
