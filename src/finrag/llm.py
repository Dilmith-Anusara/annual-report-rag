"""One function for calling a free LLM API, with saved responses.

Free tiers have small daily limits, so each distinct request is sent once and
then served from a local SQLite file.
"""

import hashlib
import json
import sqlite3
import time
from contextlib import closing

from finrag import config

MAX_ATTEMPTS = 4


def _call_gemini(prompt: str, system: str, model: str) -> str:
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=config.LLM_KEYS["gemini"])
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(system_instruction=system or None),
    )
    return response.text or ""


def _call_groq(prompt: str, system: str, model: str) -> str:
    from groq import Groq

    messages = [{"role": "system", "content": system}] if system else []
    messages.append({"role": "user", "content": prompt})
    client = Groq(api_key=config.LLM_KEYS["groq"], max_retries=0)
    response = client.chat.completions.create(model=model, messages=messages)
    return response.choices[0].message.content or ""


_PROVIDERS = {"gemini": _call_gemini, "groq": _call_groq}


def _cache() -> sqlite3.Connection:
    config.LLM_CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(config.LLM_CACHE_FILE)
    db.execute("CREATE TABLE IF NOT EXISTS responses (key TEXT PRIMARY KEY, text TEXT)")
    return db


def _is_temporary(error: Exception) -> bool:
    status = getattr(error, "status_code", None) or getattr(error, "code", None)
    return status in {429, 500, 502, 503, 504}


def generate(prompt: str, system: str = "", provider: str | None = None) -> str:
    """Send a prompt to the chosen provider, or return the saved response."""
    provider = provider or config.LLM_PROVIDER
    if provider not in _PROVIDERS:
        raise ValueError(f"Unknown LLM provider {provider!r}. Use one of {sorted(_PROVIDERS)}.")
    model = config.LLM_MODELS[provider]

    key = hashlib.sha256(json.dumps([provider, model, system, prompt]).encode()).hexdigest()
    with closing(_cache()) as db:
        row = db.execute("SELECT text FROM responses WHERE key = ?", (key,)).fetchone()
        if row:
            return row[0]

        if not config.LLM_KEYS[provider]:
            raise RuntimeError(f"Add {provider.upper()}_API_KEY to the .env file first.")

        for attempt in range(1, MAX_ATTEMPTS + 1):
            try:
                text = _PROVIDERS[provider](prompt, system, model)
                break
            except Exception as error:
                if attempt == MAX_ATTEMPTS or not _is_temporary(error):
                    raise
                time.sleep(5 * 2 ** (attempt - 1))

        if not text:
            raise RuntimeError(f"{provider} returned an empty response.")
        with db:
            db.execute("INSERT OR REPLACE INTO responses VALUES (?, ?)", (key, text))
        return text
