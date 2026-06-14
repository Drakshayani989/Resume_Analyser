import streamlit as st

from src.resume_parser import extract_text_from_pdf
from src.preprocess import clean_text
from src.skill_extractor import extract_skills
from src.scoring import calculate_score
from src.matching import process_job_description, match_skills

st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_desc = st.text_area("Paste Job Description")

if uploaded_file:

    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    text = extract_text_from_pdf("temp.pdf")
    cleaned = clean_text(text)

    skills = extract_skills(cleaned)
    score = calculate_score(skills)

    st.subheader("Skills Found")
    st.write(skills)

    st.subheader("ATS Score")
    st.write(score)

    if job_desc:

        job_skills = process_job_description(job_desc)

        match_percent, matched, missing = match_skills(skills, job_skills)

        st.subheader("Match %")
        st.write(match_percent)

        st.subheader("Matched Skills")
        st.write(matched)

        st.subheader("Missing Skills")
        st.write(missing)