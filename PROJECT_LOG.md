# Project log

A record of every decision and everything done on this project, with dates.

- **Part 1, Decisions:** what was chosen, why, and what else was considered.
- **Part 2, Work log:** what was done, what was found and what went wrong.

New entries go at the bottom of each part. Old entries are not rewritten. If a decision changes, a new one is added that names the one it replaces.

---

# Part 1: Decisions

### D1. Build a question-answering app for company annual reports
- **Date:** 2026-12-22
- **Decided by:** Student, from Claude's suggestions
- **Reason:** It uses RAG (finding the right text and giving it to an AI model to answer from), which many jobs ask for. The reports are free, and a public set of questions with correct answers already exists, so the results can be measured.
- **Also considered:** a job market analyser (good data is harder to get) and a local-language assistant (the test questions would have to be written from scratch).

### D2. Use free tools only
- **Date:** 2026-12-22
- **Decided by:** Student
- **Reason:** A requirement of the project from the start.

### D3. Run the main AI model online, and the search models on the laptop
- **Date:** 2026-12-22
- **Decided by:** Claude recommended it, student agreed to go ahead
- **Reason:** The laptop has 8 GB of RAM and 4 GB of GPU memory. That is too small for a strong AI model, but enough for the small models used for searching.
- **Also considered:** running everything on the laptop, which would limit us to small, weaker models.

### D4. Use Python 3.11 and keep large files on the F: drive
- **Date:** 2026-12-22
- **Decided by:** Claude recommended it, student agreed
- **Reason:** Some AI libraries may not support the newer Python 3.14 yet. C: had only about 10 GB free, while F: had 43 GB.

### D5. Test with FinanceBench
- **Date:** 2026-12-22
- **Decided by:** Claude recommended it as part of D1
- **Reason:** It has 150 public questions about real company reports, with the correct answer and the page that proves it.
- **Limit:** Its licence is CC BY-NC 4.0, so it can be used with credit but not commercially. The data is not stored in Git.

### D6. Start with five reports
- **Date:** 2026-12-22
- **Decided by:** Claude
- **Reason:** AMD 2022, American Express 2022, Boeing 2022, PepsiCo 2022 and Amcor 2023 are the annual reports with the most FinanceBench questions: 30 in total. That is small enough to test quickly.
- **Limit:** 30 questions are too few for strong final conclusions. More reports should be added later.

### D7. Choose the first set of tools
- **Date:** 2026-12-22
- **Decided by:** Claude
- **Reason:** All are free. The search models are small enough for the laptop, and the databases run inside Python without a separate server.
- **Tools:** PyMuPDF (reads PDFs), `bge-small-en-v1.5` (search model), `ms-marco-MiniLM-L6-v2` (puts search results in a better order), Chroma and DuckDB (databases), Streamlit (app screen).
- **Note:** These are starting choices and have not been compared with others yet.

### D8. Save every AI response
- **Date:** 2026-12-22
- **Decided by:** Claude
- **Reason:** Free services limit requests per day. Saving answers means the same question is not sent twice.

### D9. Use Gemini 3.5 Flash-Lite as the main AI model
- **Date:** 2026-12-22
- **Decided by:** Claude, using the limits the student found in their account
- **Reason:** It allows 500 requests a day, enough for about 16 runs of the 30 questions.
- **Replaces:** Gemini Helium, the first choice, which allows only 20 requests a day.

### D10. Keep Groq `gpt-oss-120b` as the backup
- **Date:** 2026-12-22
- **Decided by:** Claude recommended it, student added the key
- **Reason:** It is free and can be used to compare a second model. It allows 100 requests a day and 8,000 tokens a minute (a token is a small piece of text, often part of a word).

### D11. The student writes the code, one small step at a time
- **Date:** 2026-12-22
- **Decided by:** Student
- **Reason:** The aim is to practise coding and learn about AI, not only to finish an app. Claude explains and gives small, readable code in chat, and only changes files when asked.

### D12. Keep the working rules in `CLAUDE.md`
- **Date:** 2026-12-22
- **Decided by:** Student
- **Reason:** Claude Code reads this file at the start of each session, so the rules do not need repeating.

### D13. Understand the project before writing any code
- **Date:** 2026-12-22
- **Decided by:** Student
- **Reason:** The student stopped Lesson 1 and asked for the project to be explained first.

### D14. Keep this log
- **Date:** 2026-12-23
- **Decided by:** Student
- **Reason:** To have a dated record of every decision and its reasoning.

### D15. Name the GitHub repository `annual-report-rag`
- **Date:** 2026-12-23
- **Decided by:** Claude suggested it, student chose it
- **Reason:** The name says what the project is about and includes RAG, which employers search for.
- **Also considered:** `finrag` (less clear) and `financial-report-qa` (leaves out RAG).

### D16. Use GitHub's no-reply email address for commits
- **Date:** 2026-12-23
- **Decided by:** Claude
- **Reason:** The repository is public, and every commit shows an email address. This keeps the student's personal address private. It applies to this project only.

### D17. Make this log public and keep `CLAUDE.md` on the laptop
- **Date:** 2026-12-23
- **Decided by:** Claude suggested it, student agreed
- **Reason:** The log shows how decisions were made and is open about which parts Claude wrote. `CLAUDE.md` holds personal learning notes that nobody needs to use the project.

---

# Part 2: Work log

### 2026-12-22

**Done**
- Checked the laptop: Intel i5-11400H, 8 GB RAM, RTX 3050 with 4 GB of memory.
- Installed Python 3.11 packages in `.venv`, including PyTorch with GPU support.
- Claude wrote the setup files in `src/`, `scripts/` and `tests/`. The student has not studied them yet.
- Downloaded the FinanceBench questions and five reports.
- Added API keys for Gemini and Groq. Both services replied to a test message.
- Created an empty Git repository. Nothing has been committed yet.
- Created `CLAUDE.md`.
- Explained in chat what the project is.

**Test results**
- The GPU, search models, databases, data and Gemini checks all passed.
- All 35 pieces of evidence for the 30 questions were found on the page FinanceBench gives.
- 4 of 4 automated tests passed. They cover only the code that calls the AI services.

**Problems**
- One database check failed because the setup script used a function that DuckDB 2.0 has removed. Fixed, and the check passed.
- Free space on C: fell from about 11 GB to 3 GB. The likely cause is Windows using disk space as extra memory (the page file), but this was not proven.

### 2026-12-23

**Done**
- Created this log and added the rule to keep it to `CLAUDE.md`. Entries for 2026-12-22 were written today from that day's conversation.
- C: now has about 8 GB free.
- Connected the project to https://github.com/Dilmith-Anusara/annual-report-rag and uploaded the first commit (12 files).
- Checked before uploading that the API keys were not in any of the files. The reports and `.env` are not uploaded.
- `CLAUDE.md` and this log were left out of the upload until the student decides whether they should be public.
- Uploaded this log and added `CLAUDE.md` to `.gitignore`, so Git leaves it out.

**Not started yet**
- The app itself. No part of the question answering has been built.
