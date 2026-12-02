"""Streamlit front end for the AI Resume Analyzer & Job Recommendation System."""
import streamlit as st
import pandas as pd

from resume_parser import extract_text, parse_contact
from ats_scorer import ats_score
from job_recommender import load_jobs, recommend_jobs
from gemini_client import ask_gemini
from prompts import SYSTEM_ROLE, RESUME_REVIEW_PROMPT, SKILL_GAP_PROMPT

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")
st.title("AI Resume Analyzer & Job Recommendation System")

with st.sidebar:
    api_key = st.text_input("Gemini API key", type="password")
    target_role = st.text_input("Target role", "Generative AI Engineer")
    top_n = st.slider("Number of job recommendations", 3, 10, 5)

uploaded = st.file_uploader("Upload resume (PDF / DOCX / TXT)", type=["pdf", "docx", "txt"])
jd_text = st.text_area("Paste job description (optional)", height=150)

if uploaded and st.button("Analyze Resume"):
    resume_text = extract_text(uploaded)
    result = ats_score(resume_text, jd_text)

    col1, col2 = st.columns(2)
    col1.metric("ATS Score", f"{result['score']} / 100")
    col2.write(parse_contact(resume_text))
    st.bar_chart(pd.Series(result["breakdown"]))
    st.subheader("Skills detected")
    st.write(", ".join(result["skills_found"]) or "No known skills found")
    if result["missing_skills"]:
        st.warning("Missing skills: " + ", ".join(result["missing_skills"]))

    with st.spinner("Generating AI feedback..."):
        prompt = RESUME_REVIEW_PROMPT.format(system_role=SYSTEM_ROLE, target_role=target_role,
                                             resume_text=resume_text[:6000])
        review = ask_gemini(prompt, api_key)
    st.subheader("AI Review")
    st.write(review["summary"])
    for title in ("strengths", "weaknesses", "improvements"):
        st.markdown(f"**{title.capitalize()}**")
        for item in review[title]:
            st.markdown(f"- {item}")

    st.subheader("Recommended jobs")
    jobs = recommend_jobs(resume_text, load_jobs(), top_n)
    st.dataframe(pd.DataFrame(jobs))

    best = jobs[0]
    plan = ask_gemini(SKILL_GAP_PROMPT.format(system_role=SYSTEM_ROLE,
                      have=", ".join(result["skills_found"]),
                      need=", ".join(best["missing_skills"]) or "none"), api_key)
    st.subheader(f"Skill-gap plan for {best['title']}")
    st.table(pd.DataFrame(plan["learning_plan"]))
