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

### D18. Experiment in notebooks first, and choose based on evidence
- **Date:** 2026-12-23
- **Decided by:** Student
- **Reason:** Ideas should be tested, not assumed. Code moves to a normal Python file once it is known to work. Claude must say when an experiment is needed and why.
- **Effect on earlier choices:** The tools in D7 have not been compared with others, so they count as starting guesses until tested.

### D19. Read the reports with `sort=True`
- **Date:** 2026-12-23
- **Decided by:** Student, after testing both versions in a notebook
- **Reason:** It keeps table columns in place, so each number stays under the correct year. On Boeing page 59, the unsorted text did not show which year a number belonged to.
- **Cost:** The text is about 1.4 to 1.5 times longer over a whole report.
- **Also considered:** unsorted text, which is shorter but can mix up table columns.
- **Not tested yet:** whether it helps the AI model answer better, and whether it works on every table.

### D20. Use sorted text, but switch to unsorted text on pages that lose letters
- **Date:** 2026-12-24
- **Decided by:** Claude suggested it, student questioned and tested it
- **Replaces:** D19, which used sorted text on every page.
- **Reason:** Sorted text keeps table columns but drops letters on 12 American Express pages. Comparing the number of characters in both versions finds those pages, and none of them has a table.
- **Also considered:** a spelling checker (more complicated, and likely to flag correct names) and unsorted text everywhere (mixes up tables with blank cells).
- **Known limits:** Words inside pictures are still not read. A future page with both a table and lost letters would have its table mixed up.

### D21. Practice always goes in a notebook
- **Date:** 2026-12-24
- **Decided by:** Student
- **Reason:** `read_pdf.py` was practice, so it should have been a notebook. From now on, `.py` files are only for tested code that the app will keep.
- **Extends:** D18, which covered experiments and analysis.

### D22. Write tests as each file is finished
- **Date:** 2026-12-24
- **Decided by:** Student
- **Reason:** Tests show quickly if a later change breaks something that worked. Writing them along the way stops them piling up at the end.
- **First one:** `save_pages.py`.

### D23. Plan every step and its smaller steps before carrying on
- **Date:** 2026-12-24
- **Decided by:** Student
- **Reason:** To know where the work is going before doing it. The plan can change when new evidence shows that something is missing.

### D24. Follow the six-step plan in `PLAN.md`
- **Date:** 2026-12-24
- **Decided by:** Claude wrote it, student agreed
- **Reason:** The steps are Read, Split, Search, Answer, Measure and improve, and Share. Each one has a clear point where it is done.
- **Note:** The student said this is a personal project, so no deadline or university rules were planned for.

### D25. Keep blank pages in the saved file and skip them in Step 2
- **Date:** 2026-12-24
- **Decided by:** Student wanted the blank page left out, Claude suggested when to do it, student agreed
- **Reason:** A blank page gives the search nothing to find. Keeping it in `pages.json` means the file still has the same number of pages as the PDFs, which makes missing pages easy to notice.
- **Also considered:** removing it before saving. That would work, because each page carries its own page number, but the page counts would no longer match.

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
- Started Step 1 (Read: get the words out of the reports). The student wrote `learning/read_pdf.py`, which opens the AMD report and counts its pages. Result: 121 pages.
- Tested whether Python's built-in `open()` can read a PDF. As text it gave an error, and in the raw data a known sentence could not be found. PyMuPDF found that sentence on page 12. PyMuPDF has not been compared with other PDF libraries.
- The student read one page, then every page of the AMD report. No page is empty. The shortest has 317 characters (page 115). Pages 2, 55, 97 and 115 were checked: they are short because the real pages have little on them, not because text is missing.
- The student noticed that tables lose their layout when read as plain text, and that this may need special handling. Whether it causes wrong answers has not been tested yet.
- Found that the printed page number differs from the PDF position. For example, PDF page 55 has 52 printed at the bottom.
- The student ran the first notebook, `notebooks/01_tables.ipynb`. On AMD page 55, reading with `sort=True` kept the rows and columns of the table together.
- The student noticed that unsorted text follows a pattern (label, then one number per year). Checked this on all five reports: it holds in the main financial tables looked at, but it breaks when a table has blank cells. Boeing leaves cells blank, so on page 59 "Dividends paid" is followed by one number with nothing to show its year. The other four reports use a dash in many empty cells, which keeps the pattern.
- `sort=True` kept that Boeing number under the correct year. It has not been checked on every table.
- The student confirmed in the notebook that the Boeing "Dividends paid" number is for 2020. Following the order of the unsorted text would have given 2022, which is wrong.
- Measured the cost of `sort=True`. On Boeing page 59 (one large table) the text grew from 2,630 to 10,356 characters, and 8,071 of those are spaces. Over whole reports it is about 1.4 to 1.5 times longer.
- The student questioned whether enough had been checked before D19. It had not: only two table pages had been looked at closely, so Claude ran checks on all 1,230 pages of the five reports.
  - Passed: no odd symbols, no sideways pages, and no page flagged as having two columns by a rough check. All 35 pieces of evidence for the 30 questions are found with both reading methods. 12 pages have fewer than 30 words.
  - Problem 1: on 12 American Express pages (176 to 183 and 248 to 251), `sort=True` loses letters. For example, "election" becomes "electon". Unsorted text is correct there. Changing the letter-joining setting did not fix it. The other four reports are not affected.
  - Problem 2: words inside pictures are not read. The pie chart on American Express page 6 is an example. Four other pages have a picture covering at least 10% of the page.
- D19 is therefore under review.

**Not started yet**
- The app itself. No part of the question answering has been built.

### 2026-12-24

**Done**
- Found a way to spot pages where `sort=True` loses letters: count the characters without spaces in both versions. If the sorted version has fewer, letters were lost. Tested on all 1,230 pages, it found exactly the 12 known pages.
- A spelling checker was considered and not used. It would probably flag company names and finance terms, and it could miss a lost letter when what is left is still a real word. This was not tested.
- The student asked whether switching those pages to unsorted text would harm any tables. Checked all 12 pages with PyMuPDF's table finder and by eye: none has a table. The other 1,218 pages keep the sorted text.
- Known limit: a future report could have a page with both a table and lost letters. Switching would then mix up that table.
- The student wrote the function that picks the right version of a page and tested it on one page of each kind. Both gave the expected result.
- The student wrote `learning/save_pages.py`, which collects the text of each page with its report name and page number. The first run collected 0 pages because the line that adds each page to the list was missing. After adding it, the result was 121 pages.
- The student asked whether the user should type which PDF to read. Preparing the reports will read every PDF in the folder, so nothing needs typing. Whether the user should be able to pick a company when asking a question is still open, to be tested in the Search step.
- The student moved `count_characters` and `read_page` into `learning/page_reader.py`, so they can be tested without reading a whole report. `save_pages.py` still gives the same result: 121 pages.
- Committed the first practice code, the notebook and the updated log, and uploaded them to GitHub.
- The student wrote the first three tests in `tests/test_page_reader.py`: spaces are not counted, no letters are lost on American Express page 177, and sorted text is used for the table on Boeing page 59. All three pass. The student changed an expected value on purpose to check that the first test can fail.
- Problem: running the test file directly gave `ModuleNotFoundError`, because only pytest reads the setting that points to the `learning` folder. Tests must be run with pytest.
- The student explained which test would fail if `read_page` always returned sorted text, and answered correctly.
- Work on collecting all five reports was paused to write a full plan first.
- Committed the first tests, the plan and the updated log, and uploaded them to GitHub. All 7 tests passed before the upload.
- The student listed the PDFs in the folder with Python and found all 5. The file name without `.pdf` will be used as the report name, because FinanceBench uses the same names.
- The student counted the pages of all five reports in a notebook: 1,230 in total. `save_pages.py` must collect the same number.
- `save_pages.py` now reads all five reports and collects 1,230 pages, the same number as counted in the notebook. Part 6 of Step 1 is done.
- The student saved a small example to a JSON file in a notebook and loaded it back. The loaded data was the same as the original.
- Claude tested saving all 1,230 pages as JSON in a temporary folder, before the student adds it to `save_pages.py`. The file is about 5 MB, loads in under a second, and matches the original pages exactly.
- One of the 1,230 pages has no text: Boeing page 60. It has no pictures, only 4 drawn shapes. To remember in Step 2, because an empty page gives the search nothing to find.
- The student added saving to `learning/save_pages.py`. It wrote `data/pages.json` with all 1,230 pages. Claude checked the file: the number of pages for each report is correct, and it matches the copy from the earlier test exactly.
- The student suggested removing the blank page (Boeing page 60) because it gives no information. Claude suggested leaving it in the saved file and skipping it in Step 2 instead. Not decided yet.
- The student loaded `pages.json` in a notebook. It has 1,230 pages, and the only blank one is Boeing page 60. The student agreed to keep it in the file and skip it in Step 2 (D25).
- The student wrote two tests in `tests/test_saved_pages.py`: all pages are saved, and position 200 is AMD page 45. All 9 tests pass.
- The student noticed that the fixed number 1,230 would make the first test fail when more reports are added. Claude tested a version that counts the pages in the PDFs instead, and it passes. The student has not added it yet.
- The student changed the first test to count the pages in the PDFs, so it no longer depends on the number 1,230. All 9 tests pass.
- The student explained that the second test would fail if a report such as ADOBE were added, because the order changes. Claude tried a version that finds the page by report and page number and compares its text with the PDF. It passed on the real file and with a made-up ADOBE report placed first, and it failed when the page numbers were made one too low, as it should. The student has not added it yet.
- The student replaced the second test with one that finds a page by its report name and page number, then compares its text with the PDF. All 9 tests pass. Step 1 (Read) is finished.
- Committed the saving code, the notebook, the new tests, the plan and this log, and uploaded them to GitHub.
