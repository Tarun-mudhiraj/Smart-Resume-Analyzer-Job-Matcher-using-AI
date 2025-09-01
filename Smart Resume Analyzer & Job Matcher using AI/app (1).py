import streamlit as st
from app.resume_parser import extract_text_from_pdf
from app.job_matcher import match_resume_to_jobs
from app.utils import load_jobs

st.title("Smart Resume Analyzer & Job Matcher")

uploaded_file = st.file_uploader("Upload your Resume (PDF)", type="pdf")
if uploaded_file:
    with open("temp_resume.pdf", "wb") as f:
        f.write(uploaded_file.read())
    resume_text = extract_text_from_pdf("temp_resume.pdf")
    st.text_area("Extracted Resume Text", resume_text)

    jobs = load_jobs("data/job_descriptions.csv")
    matched_jobs = match_resume_to_jobs(resume_text, jobs)
    st.subheader("Top Job Matches")
    st.write(matched_jobs[['role', 'score']].head())

# Project by Bangla Tarun
# Email: mudhirajtarun04@gmail.com
# Mobile: 8328057396