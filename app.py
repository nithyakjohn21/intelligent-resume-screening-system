import streamlit as st
from resume_matcher import final_score

st.set_page_config(page_title="Intelligent Resume Screening System", layout="wide")

st.title("Intelligent Resume Screening System")
st.write("Compare a resume with a job description using NLP and skill matching.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Resume Text")
    resume_text = st.text_area("Paste resume content here", height=300)

with col2:
    st.subheader("Job Description")
    job_description = st.text_area("Paste job description here", height=300)

if st.button("Analyze Match"):
    if not resume_text or not job_description:
        st.warning("Please enter both resume text and job description.")
    else:
        result = final_score(resume_text, job_description)

        st.subheader("Matching Result")
        st.metric("Final Match Score", f"{result['total_score']}%")
        st.metric("Text Similarity Score", f"{result['similarity_score']}%")
        st.metric("Skill Match Score", f"{result['skill_score']}%")

        st.subheader("Matched Skills")
        if result["matched_skills"]:
            st.success(", ".join(result["matched_skills"]))
        else:
            st.info("No matched skills found.")

        st.subheader("Missing Skills")
        if result["missing_skills"]:
            st.error(", ".join(result["missing_skills"]))
        else:
            st.success("No missing skills found.")
