"""Download the FinanceBench questions and the starter annual reports."""

import requests

from finrag import config

BASE_URL = "https://raw.githubusercontent.com/patronus-ai/financebench/main"


def download(url: str, target) -> None:
    if target.exists():
        print(f"already have  {target.name}")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    response = requests.get(url, timeout=120)
    response.raise_for_status()
    partial = target.with_name(target.name + ".part")
    partial.write_bytes(response.content)
    partial.replace(target)
    print(f"downloaded    {target.name} ({len(response.content) / 1e6:.1f} MB)")


def main() -> None:
    for name in ("financebench_open_source", "financebench_document_information"):
        download(f"{BASE_URL}/data/{name}.jsonl", config.BENCH_DIR / f"{name}.jsonl")
    for doc in config.STARTER_DOCS:
        download(f"{BASE_URL}/pdfs/{doc}.pdf", config.PDF_DIR / f"{doc}.pdf")


if __name__ == "__main__":
    main()
