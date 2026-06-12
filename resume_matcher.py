import re
from typing import List, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skills import SKILLS


def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9+#. ]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_skills(text: str) -> List[str]:
    cleaned = clean_text(text)
    found = []

    for skill in SKILLS:
        if skill.lower() in cleaned:
            found.append(skill)

    return sorted(set(found))


def calculate_similarity(resume_text: str, job_description: str) -> float:
    documents = [clean_text(resume_text), clean_text(job_description)]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return round(score * 100, 2)


def calculate_skill_match(resume_text: str, job_description: str) -> Tuple[float, List[str], List[str]]:
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    if not job_skills:
        return 0.0, [], []

    matched_skills = sorted(set(resume_skills).intersection(set(job_skills)))
    missing_skills = sorted(set(job_skills) - set(resume_skills))

    skill_score = round((len(matched_skills) / len(job_skills)) * 100, 2)

    return skill_score, matched_skills, missing_skills


def final_score(resume_text: str, job_description: str) -> dict:
    similarity_score = calculate_similarity(resume_text, job_description)
    skill_score, matched_skills, missing_skills = calculate_skill_match(resume_text, job_description)

    total_score = round((0.6 * skill_score) + (0.4 * similarity_score), 2)

    return {
        "total_score": total_score,
        "similarity_score": similarity_score,
        "skill_score": skill_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
