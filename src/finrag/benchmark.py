"""Load FinanceBench questions."""

import json

from finrag import config


def load_questions(docs: list[str] | None = None) -> list[dict]:
    """Return the questions, optionally only those about the given reports."""
    with open(config.QUESTIONS_FILE, encoding="utf-8") as f:
        questions = [json.loads(line) for line in f if line.strip()]
    if docs is None:
        return questions
    return [q for q in questions if q["doc_name"] in docs]


def evidence_pages(question: dict) -> set[tuple[str, int]]:
    """Return (report, page) pairs holding the answer. Pages count from zero."""
    return {(e["doc_name"], e["evidence_page_num"]) for e in question["evidence"]}
