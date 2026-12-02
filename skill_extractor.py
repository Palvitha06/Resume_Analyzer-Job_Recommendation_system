"""Keyword based skill extraction using the master skill list."""
import re
from skills_db import ALL_SKILLS


def extract_skills(text):
    """Return the set of known skills that appear in the given text."""
    text = text.lower()
    found = set()
    for skill in ALL_SKILLS:
        pattern = r"(?<![\w+#.])" + re.escape(skill) + r"(?![\w+#])"
        if re.search(pattern, text):
            found.add(skill)
    return found
