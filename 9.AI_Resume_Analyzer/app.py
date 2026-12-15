import sys

print("PYTHON:", sys.executable)

import crewai

print("CREWAI:", crewai.__file__)

import streamlit as st

from tools.pdf_reader import extract_resume_text
from crew import resume_crew

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.write("Analyze your resume against a job description using AI.")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description",
    height=200
)

if st.button("Analyze Resume"):

    if uploaded_file is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        try:
            with st.spinner("Extracting resume text..."):
                resume_text = extract_resume_text(uploaded_file)

            if not resume_text.strip():
                st.error("No readable text found in this PDF.")

            else:
                with st.spinner("Gemini is analyzing your resume..."):

                    result = resume_crew.kickoff(
                        inputs={
                            "resume_text": resume_text,
                            "job_description": job_description
                        }
                    )

                st.success("Resume Analysis Completed!")

                st.subheader("AI Resume Analysis")
                st.markdown(str(result))

        except Exception as e:
            st.error(f"Something went wrong: {e}")
