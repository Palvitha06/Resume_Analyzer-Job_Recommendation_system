"""Content based job recommendation using TF-IDF similarity and skill overlap."""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from skill_extractor import extract_skills


def load_jobs(path="jobs.csv"):
    jobs = pd.read_csv(path)
    jobs["text"] = jobs["title"] + " " + jobs["skills"] + " " + jobs["description"]
    return jobs


def recommend_jobs(resume_text, jobs, top_n=5):
    resume_skills = extract_skills(resume_text)
    vec = TfidfVectorizer(stop_words="english")
    job_matrix = vec.fit_transform(jobs["text"])
    sim = cosine_similarity(vec.transform([resume_text]), job_matrix).ravel()

    rows = []
    for idx, job in jobs.iterrows():
        req = {s.strip().lower() for s in job["skills"].split(",")}
        matched = sorted(resume_skills & req)
        missing = sorted(req - resume_skills)
        overlap = len(matched) / len(req) if req else 0
        final = 0.6 * sim[idx] + 0.4 * overlap
        rows.append({"title": job["title"], "company": job["company"],
                     "location": job["location"], "match": round(float(final) * 100, 1),
                     "matched_skills": matched, "missing_skills": missing})
    return sorted(rows, key=lambda r: r["match"], reverse=True)[:top_n]
