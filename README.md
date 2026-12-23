# Financial Report Analyst

Ask questions about company annual reports and get answers with page citations, or a clear "not found" when the report doesn't say.

**Research question:** which retrieval methods most improve accuracy and reduce hallucinations in financial question answering?

## Status

- [x] Environment, starter data and LLM connection
- [ ] Basic RAG: split reports into passages, search them, answer with citations
- [ ] Evaluation: retrieval hit rate, answer accuracy, citation correctness
- [ ] Experiments: passage size, keyword vs vector vs hybrid search, reranking
- [ ] SQL for number questions
- [ ] Demo app and results table

## Setup (Windows, Python 3.11, NVIDIA GPU)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install torch==2.14.1 --index-url https://download.pytorch.org/whl/cu126
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -e .
copy .env.example .env    # then add a free API key
.\.venv\Scripts\python.exe scripts\download_data.py
.\.venv\Scripts\python.exe scripts\check_setup.py
```

Free API keys: [Gemini](https://aistudio.google.com/apikey) or [Groq](https://console.groq.com/keys).

## Layout

| Path | Purpose |
|---|---|
| `src/finrag/config.py` | Paths, model names and the list of starter reports |
| `src/finrag/benchmark.py` | Loads the FinanceBench questions and evidence pages |
| `src/finrag/llm.py` | Calls Gemini or Groq and saves every response |
| `scripts/` | Data download and setup check |
| `tests/` | Automated tests, run with `python -m pytest` |
| `data/`, `.cache/` | Reports, databases and downloaded models (not in Git) |

## Data

Questions, answers and reports come from [FinanceBench](https://github.com/patronus-ai/financebench) ([paper](https://arxiv.org/abs/2311.11944)). Its Hugging Face page lists the licence as CC BY-NC 4.0 (non-commercial, with credit), so the data is downloaded by script and not stored in this repository.
