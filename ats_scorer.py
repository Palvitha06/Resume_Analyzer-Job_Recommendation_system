"""Rule based ATS score (out of 100) for a resume."""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from resume_parser import parse_contact, detect_sections
from skill_extractor import extract_skills

ACTION_VERBS = ["developed", "built", "designed", "implemented", "created", "analyzed",
                "led", "improved", "automated", "deployed", "optimized", "trained"]
WEIGHTS = {"skills": 40, "relevance": 25, "sections": 15, "contact": 10, "impact": 10}


def keyword_relevance(resume_text, jd_text):
    """TF-IDF cosine similarity between the resume and a job description."""
    if not jd_text.strip():
        return 0.0
    vec = TfidfVectorizer(stop_words="english")
    matrix = vec.fit_transform([resume_text, jd_text])
    return float(cosine_similarity(matrix[0], matrix[1])[0][0])


def ats_score(resume_text, jd_text=""):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text) if jd_text.strip() else set()

    # 1. Skill match (40): share of required skills present; otherwise breadth of skills
    if jd_skills:
        skill_ratio = len(resume_skills & jd_skills) / len(jd_skills)
    else:
        skill_ratio = min(len(resume_skills) / 20, 1.0)

    # 2. Relevance to the job description (25)
    relevance = keyword_relevance(resume_text, jd_text) if jd_text.strip() else 0.8 * skill_ratio

    # 3. Section completeness (15)
    sections = detect_sections(resume_text)
    section_ratio = min(len(sections) / 6, 1.0)

    # 4. Contact details (10)
    contact = parse_contact(resume_text)
    contact_ratio = sum(v is not None for v in contact.values()) / 2

    # 5. Impact: action verbs and quantified achievements (10)
    lower = resume_text.lower()
    verbs = sum(v in lower for v in ACTION_VERBS)
    numbers = len(re.findall(r"\d+%|\d+\+|\b\d{2,}\b", resume_text))
    impact_ratio = min((verbs / 6 + min(numbers, 5) / 5) / 2, 1.0)

    parts = {"skills": skill_ratio, "relevance": min(relevance * 2, 1.0) if jd_text.strip() else relevance,
             "sections": section_ratio, "contact": contact_ratio, "impact": impact_ratio}
    breakdown = {k: round(parts[k] * WEIGHTS[k], 1) for k in WEIGHTS}
    return {"score": round(sum(breakdown.values())), "breakdown": breakdown,
            "skills_found": sorted(resume_skills), "missing_skills": sorted(jd_skills - resume_skills),
            "sections_found": sections}
