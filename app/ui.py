
import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import json
import tempfile
import os

from app.extractor import extract_resume_text
from app.llm_extractor import analyze_resume

st.set_page_config(
    page_title="AI Resume Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Information Extractor")
st.caption("Extract structured candidate information from PDF and DOCX resumes.")

st.divider()

st.subheader("Upload Resume")

uploaded_file = st.file_uploader(
    "Choose a resume",
    type=["pdf", "docx"]
)

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("🚀 Extract Information", type="primary"):

        temp_path = None

        try:
            with st.spinner("Analyzing resume with Gemini..."):

                suffix = os.path.splitext(uploaded_file.name)[1]

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=suffix
                ) as temp_file:
                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                resume_text = extract_resume_text(temp_path)
                result = analyze_resume(resume_text)

            st.success("Resume extraction completed!")

            st.divider()
            st.subheader("Candidate Information")

            col1, col2 = st.columns(2)

            with col1:
                st.text_input("Full Name", result["name"])
                st.text_input("Email", result["email"])

            with col2:
                st.text_input("Phone", result["phone"])
                st.text_input(
                    "Experience (Years)",
                    str(result["total_experience_years"])
                )

            st.subheader("Extracted Skills")
            st.write(", ".join(result["skills"]))

            st.divider()
            st.subheader("JSON Output")

            st.json(result)

            st.download_button(
                label="⬇️ Download JSON",
                data=json.dumps(result, indent=4),
                file_name="resume_extracted.json",
                mime="application/json"
            )

        except Exception as e:
            st.error(f"Extraction failed: {e}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)
