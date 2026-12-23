"""Paths and settings. Import this before any Hugging Face library."""

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

DATA_DIR = ROOT / "data"
PDF_DIR = DATA_DIR / "pdfs"
BENCH_DIR = DATA_DIR / "financebench"
QUESTIONS_FILE = BENCH_DIR / "financebench_open_source.jsonl"
CHROMA_DIR = DATA_DIR / "chroma"
CACHE_DIR = ROOT / ".cache"
LLM_CACHE_FILE = CACHE_DIR / "llm_cache.sqlite"

# Keep downloaded models inside the project, not on C:.
os.environ["HF_HOME"] = str(CACHE_DIR / "huggingface")
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

# Small models that fit together in 4 GB of VRAM.
EMBED_MODEL = "BAAI/bge-small-en-v1.5"
RERANK_MODEL = "cross-encoder/ms-marco-MiniLM-L6-v2"

# The five annual reports with the most FinanceBench questions.
STARTER_DOCS = [
    "AMD_2022_10K",
    "AMERICANEXPRESS_2022_10K",
    "BOEING_2022_10K",
    "PEPSICO_2022_10K",
    "AMCOR_2023_10K",
]

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini").strip().lower()
LLM_MODELS = {
    "gemini": os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip(),
    "groq": os.getenv("GROQ_MODEL", "openai/gpt-oss-120b").strip(),
}
LLM_KEYS = {
    "gemini": os.getenv("GEMINI_API_KEY", "").strip(),
    "groq": os.getenv("GROQ_API_KEY", "").strip(),
}
