"""Check that every part of the environment works. Run after installing.

Add names to run only some checks, for example: check_setup.py data llm
"""

import sys

from finrag import config


def check_gpu() -> str:
    import torch

    if not torch.cuda.is_available():
        raise RuntimeError("PyTorch cannot see the GPU")
    return f"{torch.cuda.get_device_name(0)}, PyTorch {torch.__version__}"


def check_embeddings() -> str:
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(config.EMBED_MODEL)
    vectors = model.encode(
        ["Revenue rose 10% in 2022.", "Sales increased last year.", "The cat slept."],
        normalize_embeddings=True,
    )
    related, unrelated = float(vectors[0] @ vectors[1]), float(vectors[0] @ vectors[2])
    if related <= unrelated:
        raise RuntimeError("similarity scores look wrong")
    return f"on {model.device}, related {related:.2f} > unrelated {unrelated:.2f}"


def check_reranker() -> str:
    from sentence_transformers import CrossEncoder

    model = CrossEncoder(config.RERANK_MODEL)
    good, bad = model.predict(
        [("What was revenue?", "Revenue was $5 million."), ("What was revenue?", "The cat slept.")]
    )
    if good <= bad:
        raise RuntimeError("reranker scores look wrong")
    return "ranks the relevant passage first"


def check_databases() -> str:
    import chromadb
    import duckdb

    collection = chromadb.EphemeralClient().create_collection("check")
    collection.add(ids=["a", "b"], embeddings=[[1.0, 0.0], [0.0, 1.0]], documents=["a", "b"])
    if collection.query(query_embeddings=[[0.9, 0.1]], n_results=1)["ids"] != [["a"]]:
        raise RuntimeError("Chroma returned the wrong result")
    if duckdb.sql("SELECT 1 + 1").fetchall() != [(2,)]:
        raise RuntimeError("DuckDB returned the wrong result")
    return "Chroma and DuckDB"


def check_data() -> str:
    """Check the reports are present and the benchmark's page numbers match them."""
    import pymupdf

    from finrag.benchmark import load_questions

    questions = load_questions(config.STARTER_DOCS)
    matched = total = 0
    for question in questions:
        for evidence in question["evidence"]:
            with pymupdf.open(config.PDF_DIR / f"{evidence['doc_name']}.pdf") as pdf:
                page = set(pdf[evidence["evidence_page_num"]].get_text().split())
            expected = set(evidence["evidence_text"].split())
            total += 1
            matched += len(expected & page) / len(expected) > 0.7
    if matched / total < 0.9:
        raise RuntimeError(f"only {matched}/{total} evidence passages are on the expected page")
    return f"{len(questions)} questions, {matched}/{total} evidence passages on the expected page"


def check_llm() -> str:
    from finrag.llm import generate

    reply = generate("Reply with the single word: ready")
    return f"{config.LLM_MODELS[config.LLM_PROVIDER]} replied {reply.strip()[:40]!r}"


CHECKS = {
    "gpu": check_gpu,
    "embeddings": check_embeddings,
    "reranker": check_reranker,
    "databases": check_databases,
    "data": check_data,
    "llm": check_llm,
}


def main() -> int:
    names = [name.lower() for name in sys.argv[1:]] or list(CHECKS)
    unknown = [name for name in names if name not in CHECKS]
    if unknown:
        sys.exit(f"Unknown check: {', '.join(unknown)}. Choose from: {', '.join(CHECKS)}")

    failed = 0
    for name in names:
        try:
            print(f"[ OK ] {name}: {CHECKS[name]()}")
        except Exception as error:
            failed += 1
            print(f"[FAIL] {name}: {error}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
