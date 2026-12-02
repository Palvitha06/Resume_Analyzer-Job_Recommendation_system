"""Resume text extraction and basic information parsing."""
import re
import io

import pdfplumber
from docx import Document

EMAIL_RE = re.compile(r"[\w\.-]+@[\w\.-]+\.\w+")
PHONE_RE = re.compile(r"(?:\+91[\s-]?)?[6-9]\d{9}")
SECTION_HEADS = ["summary", "objective", "education", "skills", "projects",
                 "experience", "internship", "certifications", "achievements"]


def extract_text(uploaded_file):
    """Return plain text from a PDF, DOCX or TXT file-like object."""
    name = uploaded_file.name.lower()
    data = uploaded_file.read()
    if name.endswith(".pdf"):
        with pdfplumber.open(io.BytesIO(data)) as pdf:
            pages = [(p.extract_text() or "") for p in pdf.pages]
        text = "\n".join(pages)
    elif name.endswith(".docx"):
        doc = Document(io.BytesIO(data))
        text = "\n".join(p.text for p in doc.paragraphs)
    else:
        text = data.decode("utf-8", errors="ignore")
    return clean_text(text)


def clean_text(text):
    """Normalise whitespace while keeping line breaks for section detection."""
    text = text.replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def parse_contact(text):
    email = EMAIL_RE.search(text)
    phone = PHONE_RE.search(text)
    return {"email": email.group() if email else None,
            "phone": phone.group() if phone else None}


def detect_sections(text):
    """Return the list of standard resume sections found in the text."""
    found = []
    lower = text.lower()
    for head in SECTION_HEADS:
        if re.search(rf"^\s*{head}\b", lower, flags=re.MULTILINE):
            found.append(head)
    return found
