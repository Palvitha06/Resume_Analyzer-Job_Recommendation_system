"""Prompt templates used with the Gemini model (prompt engineering layer)."""

SYSTEM_ROLE = (
    "You are an expert technical recruiter and career coach with 10 years of experience "
    "reviewing resumes for fresher and entry-level engineering roles."
)

RESUME_REVIEW_PROMPT = """{system_role}

TASK: Review the resume below for the target role "{target_role}".
Think step by step internally, but return ONLY valid JSON (no markdown, no commentary).

RULES:
1. Base every statement only on the resume text. Do not invent skills or experience.
2. Keep each list item under 25 words.
3. Give 3 to 5 items in every list.

JSON SCHEMA:
{{
  "summary": "two sentence professional summary",
  "strengths": ["..."],
  "weaknesses": ["..."],
  "improvements": ["specific, actionable rewrite suggestions"],
  "suggested_roles": ["..."]
}}

EXAMPLE (few-shot):
Resume line: "Worked on a chatbot project."
Improvement: "Rewrite as: Built a Python chatbot using Gemini API that answered 200+ FAQs with 90% accuracy."

RESUME:
\"\"\"
{resume_text}
\"\"\"
"""

SKILL_GAP_PROMPT = """{system_role}

The candidate has these skills: {have}.
The target role needs these skills: {need}.
Return ONLY valid JSON:
{{"learning_plan": [{{"skill": "...", "why_it_matters": "...", "resource": "...", "weeks": 2}}]}}
Prioritise the skills that appear most often in job postings.
"""
