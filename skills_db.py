"""Master list of skills used for keyword-based skill extraction."""

SKILLS = {
    "Programming": ["python", "java", "c", "c++", "javascript", "sql", "r", "matlab", "html", "css"],
    "Data & ML": ["machine learning", "deep learning", "nlp", "computer vision", "pandas", "numpy",
                  "scikit-learn", "tensorflow", "pytorch", "keras", "opencv", "data analysis",
                  "data visualization", "feature engineering", "statistics"],
    "Generative AI": ["generative ai", "prompt engineering", "llm", "large language models", "langchain",
                      "rag", "gemini", "openai", "chatgpt", "hugging face", "transformers",
                      "vector database", "faiss", "embeddings", "fine-tuning"],
    "Web & Tools": ["streamlit", "flask", "django", "fastapi", "react", "node.js", "git", "github",
                    "docker", "rest api", "linux", "excel", "power bi", "tableau", "n8n"],
    "Cloud & Databases": ["aws", "azure", "gcp", "mysql", "mongodb", "postgresql", "firebase"],
    "Soft Skills": ["communication", "teamwork", "leadership", "problem solving", "time management",
                    "critical thinking"],
}

ALL_SKILLS = sorted({s for group in SKILLS.values() for s in group})
