"""Thin wrapper around the Google Gemini API (google-genai SDK)."""
import json
import os
import re
import time

from google import genai
from google.genai import types

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def _client(api_key=None):
    return genai.Client(api_key=api_key or os.getenv("GEMINI_API_KEY"))


def ask_gemini(prompt, api_key=None, retries=5):
    """Send a prompt and return the parsed JSON response as a dict."""
    client = _client(api_key)
    config = types.GenerateContentConfig(temperature=0.3,
                                         response_mime_type="application/json")
    last_error = None
    for attempt in range(retries):
        try:
            reply = client.models.generate_content(model=MODEL, contents=prompt, config=config)
            return _parse_json(reply.text)
        except Exception as err:          # network error or malformed JSON
            last_error = err
            time.sleep(5 ** (attempt+1))      # exponential back-off
    raise RuntimeError(f"Gemini request failed: {last_error}")


def _parse_json(text):
    """Strip code fences if present and load JSON."""
    text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.MULTILINE).strip()
    return json.loads(text)
