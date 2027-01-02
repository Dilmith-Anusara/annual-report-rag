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

### D26. Test whether Gemini can read a chart, in Step 4
- **Date:** 2026-12-24
- **Decided by:** Student asked whether AI could read the pictures, Claude suggested when to test it, student agreed
- **Reason:** The pie chart on American Express page 6 is the only large picture found whose numbers are missing from our text. The connection to Gemini is taught in Step 4, so the experiment fits there.
- **Also considered:** doing it now (it would mean learning the AI connection early for one page) and leaving it out unless it caused wrong answers.
- **Risk:** The model could misread the chart, so its answer must be compared with the real one before it is used.

### D27. Share 5 lines between neighbouring chunks for now
- **Date:** 2026-12-26
- **Decided by:** Claude suggested it, student agreed and asked to test other numbers later
- **Reason:** In a rough check, 5 lines included the start of the cut sentence on 88% of the pages that seem to start in the middle of one. With 3 lines it was 68%.
- **Cost:** More repeated text.
- **Also considered:** 3, 4, 6 and 8 lines, and sharing in both directions.
- **Not final:** The number and the 400-token chunk size are both starting guesses. Step 3 will compare a few values by how often the search finds the right page.

### D28. Copy the latest line with years into the next chunk (as an experiment)
- **Date:** 2026-12-27
- **Decided by:** Student suggested copying lines from the top of the page, Claude tested it and suggested copying only the line with years, student agreed
- **Reason:** On all the reports, table chunks with no year went from 47 to 7, with about 1% more text.
- **Also considered:** copying the first 2, 5 or 8 lines of the page. The first 5 lines left 19 chunks with no year and added 30% more text. That version would also keep the table title and the units.
- **Not final:** It stays in the notebook until we have checked that the copied years belong to the right table.

### D29. Use the fix in the app, with a stricter rule for finding the years
- **Date:** 2026-12-27
- **Decided by:** Student suggested the white space rule and moved the fix into `splitter.py`, after Claude tested it
- **Replaces:** the rule in D28 (any line with two years). Now the years must be in at least two separate columns.
- **Reason:** The first rule copied a wrong line on Amcor page 101. With the new rule, table chunks with no year go from 47 to 9 on all the reports, and from 9 to 1 on the pages that hold evidence for the test questions.
- **Also considered:** looking for the words "in millions" (only 100 of 357 rows of years have them on the same line).
- **Known problem:** At least 9 of the 132 table chunks that get a copied line have a wrong or unrelated one. None of these pages holds evidence for the test questions.

### D30. Use the vector database Chroma
- **Date:** 2026-12-29
- **Decided by:** Student
- **Reason:** The student wants to learn how vector databases work. It is not needed for speed: our own search takes about 0.04 seconds for 3,038 chunks.
- **Also considered:** keeping only our own search with NumPy, which is simpler and always exact.
- **Why Chroma:** It is free, already installed, and runs on the laptop without a server or an account.
- **Checked:** On the 30 test questions it gives the same 5 results as our own search for 29, and finds the right page for the same number of questions (10).

### D31. Which embedding models to test
- **Date:** 2026-12-29
- **Decided by:** Student asked to try other embedding techniques, Claude suggested the models, student agreed to the plan
- **To test:** `BAAI/bge-base-en-v1.5` (438 MB), a bigger version of our model, and `BatuhanECB/FinModernBERT-embed-large-v1` (1.6 GB), trained on financial text. Its makers say they removed text that overlaps with finance test sets, including FinanceBench.
- **Not used:** `Snorkeler/BGE-Finetuned-FinBench`. Its page shows a training set of 150 examples with at least 17 FinanceBench questions in the examples it prints. The free FinanceBench set also has 150 questions, so it was almost certainly trained on our test. Its score would not be fair.
- **Not used:** `Xeolus/fin_embed_large`. It was trained on about 50 annual reports of S&P 500 companies, without saying which ones. Ours could be among them.
- **Kept for later:** `Qwen/Qwen3-Embedding-0.6B` (1.2 GB), if the others do not help.

### D32. Keep the list of embedding models short
- **Date:** 2026-12-29
- **Decided by:** Student asked how people in industry choose instead of testing a big list, Claude suggested the change, student asked Claude to put it in the notebook
- **Replaces:** the list of models to test in D31.
- **Decision:** Test one last model, `ibm-granite/granite-embedding-small-english-r2` (95 MB), and leave out `FinModernBERT-embed-large-v1`.
- **Reason:** People usually remove most models by their limits, then test only a few on their own questions. FinModernBERT is a 1.6 GB download and its own page says it is weak on tables. Granite is small and its makers tested it on tables.
- **Rule, set before seeing Granite's score:** change the model only if a new one finds 15 or more of the 30 questions. Otherwise keep `bge-small-en-v1.5` (10 of 30). A gain of 1 or 2 can be luck.
- **Also considered:** testing `Alibaba-NLP/gte-modernbert-base` (298 MB) and `Qwen/Qwen3-Embedding-0.6B` (1.2 GB) too.

### D33. Keep the embedding model bge-small
- **Date:** 2026-12-29
- **Decided by:** the rule in D32, which Claude suggested and the notebook states
- **Reason:** Granite finds 12 of the 30 questions, `bge-small` and `bge-base` find 10. The rule asked for 15 or more. Granite finds 4 questions that `bge-small` misses and misses 2 that it finds. A difference like this, or bigger, happens by luck about 2 times in 3.
- **Also considered:** changing to Granite anyway. It has the best score and the smallest file, so it can be tested once more in part 6 with the best search method.

### D34. Test one more embedding model, Qwen3-Embedding-0.6B, and add question rewriting to the plan
- **Date:** 2026-12-29
- **Decided by:** Student, after asking for a web search and asking why Qwen. Claude suggested both.
- **Replaces:** the part of D32 that says Granite is the last model to test. The rule of D32 stays: change the model only if it finds 15 or more.
- **Reason:** Qwen has the best published FinanceBench score (75) among the models that are easy to use here: 1.2 GB, Apache 2.0 licence, no account.
- **Also considered:** EmbeddingGemma-300m (78, needs an account and accepting terms), EmbeddingGemma-2 (76, also has image and sound parts), Snowflake arctic-embed-l-v2.0 (76, 2.3 GB).
- **Only one more model:** each extra model gives luck another chance to look like a real improvement.

### D35. Keep bge-small after testing Qwen
- **Date:** 2026-12-29
- **Decided by:** the rule in D32, kept in D34
- **Reason:** Qwen finds 13 of the 30 questions and the rule asked for 15 or more. It finds 4 questions that `bge-small` misses and misses 1 that it finds. If the two models were equally good, a difference this big or bigger would still happen about 3 times in 8.
- **What we do not know:** Qwen may really be a little better. 30 questions are too few to tell.
- **Also considered:** changing to Qwen anyway. It is about 9 times the file size of `bge-small`. It can be tested again in part 6 with the best search method.

### D36. Check the best methods on new questions in part 6
- **Date:** 2026-12-29
- **Decided by:** Claude suggested it, student agreed
- **Reason:** We compare many methods on the same 30 questions, so the best score may partly be luck. Questions that played no part in the choice give a fairer check.
- **Which questions:** 21 FinanceBench questions, 3 on each of 7 annual reports we have not used: 3M 2022, AES 2022, Best Buy 2023, CVS Health 2022, Johnson & Johnson 2022, Pfizer 2021 and Verizon 2022.
- **Limit:** 21 questions are still few, so a small difference can still be luck.

### D37. Do not combine word search with search by meaning
- **Date:** 2026-12-29
- **Decided by:** the test results. Claude had said before the test that we move on if neither way beats search by meaning alone.
- **Reason:** Right page in the best 5, out of 30 questions:

| Model | Alone | Fixed places (3 + 2) | Shared ranking |
|---|---|---|---|
| `bge-small` | 10 | 7 | 7 |
| Qwen | 13 | 9 | 10 |

- **Likely reason:** our word search is much weaker (6 of 30) and often picks the wrong company, so it pushes out good results.
- **Also considered:** giving word search less weight. Not tested: trying many weights on the same 30 questions could find one that is only lucky.
- **May look at again:** in part 5, if the search is limited to one company, word search can no longer pick the wrong one.

### D38. Rewrite the question before testing a reranker
- **Date:** 2026-12-29
- **Decided by:** Claude suggested it, student agreed
- **Reason:** All four embedding models miss the same 14 questions. For some of them the question's words, such as "quick ratio", are not on the right page. In a small FinanceBench project on GitHub, rewriting the question helped the most.
- **Also considered:** testing the reranker first, as planned. In Claude's rough tests with `bge-small`, a small reranker found 9 and 7 of 30, not more than the 10 we have. A stronger one is tested later.

### D39. Use question rewriting, with Qwen, as the best method so far
- **Date:** 2026-12-30
- **Decided by:** the rule set before the test (15 or more of 30)
- **Results:** right page in the best 5, out of 30 questions:

| What we search with | `bge-small` | Qwen |
|---|---|---|
| Old question | 10 | 13 |
| Replace (only the new words) | 14 | 17 |
| Add (old question and new words) | 11 | 17 |

- **Replaces:** D35 (keep `bge-small`). Qwen with rewriting is the first method that passes the rule.
- **Replace or Add:** not decided. Both find 17 with Qwen. Compared with the old question, Replace gains 8 and loses 4, Add gains 6 and loses 2. Both go to the check on new questions in part 6.
- **What we do not know:** this can still be partly luck. We have tried many methods on the same 30 questions, and Gemini may write other words next time.
- **Cost:** every question needs one extra request to Gemini, about 2 seconds, and counts towards the free daily limit.

### D40. Test one reranker, gte-reranker-modernbert-base
- **Date:** 2026-12-30
- **Decided by:** Claude chose the model, student agreed to test one stronger reranker
- **Reason:** In a comparison of six rerankers on FinanceBench by a project on GitHub, it was the best at finding the evidence in the top 5 (0.38, against 0.36 for `bge-reranker-v2-m3` and 0.23 for `bge-reranker-base`). It is 598 MB, has an Apache 2.0 licence and needs no account.
- **Rule, set before seeing any score:** use the reranker only if it finds 20 or more of 30 in the best 5. Without it we find 17. The most it can reach is 24 (Replace) or 23 (Add), because it only sees the best 20 chunks.
- **Warning from the same comparison:** when the AI model gets a lot of text (8,000 tokens), the better reranker hardly changes how many answers are correct. So giving Gemini more chunks may work as well. We test that in Step 4.

### D41. Do not use the reranker
- **Date:** 2026-12-30
- **Decided by:** the rule in D40 (20 or more of 30)
- **Results:** right page in the best 5, with Qwen and rewritten questions:

| | Without reranker | With reranker |
|---|---|---|
| Replace | 17 | 19 |
| Add | 17 | 18 |

- **Reason:** Both scores are below 20. Replace gains 5 questions and loses 3, Add gains 4 and loses 3, which can easily be luck. The reranker also takes about 1 second for each question and needs a 598 MB model.
- **Simpler idea to test in Step 4:** without a reranker, the best 10 chunks already hold the right page for 21 questions. Gemini could read 10 chunks instead of 5.
- **Also considered:** trying more rerankers. Each extra model gives luck another chance.

### D42. Which ways of splitting to test
- **Date:** 2026-12-30
- **Decided by:** Claude suggested, student agreed
- **To test:** one chunk per page in the results, whole pages, and chunks of 800 tokens. All with Qwen and rewritten questions.
- **Rule, set before seeing any score:** change the way we split only if a test finds 20 or more of 30.
- **Not tested any more:** adding the company and year to each chunk, because only 3 (Replace) and 7 (Add) of the 150 best results come from the wrong company. Other numbers of shared lines are also left out, to keep the number of tests small.

### D43. Keep chunks of 400 tokens
- **Date:** 2026-12-30
- **Decided by:** the rule in D42 (20 or more of 30)
- **Results:** right page in the best 5, with Qwen and rewritten questions:

| Way | Replace | Add | Tokens in the best 5 |
|---|---|---|---|
| Now (400 tokens) | 17 | 17 | about 1,750 |
| One chunk per page | 19 | 19 | about 1,760 |
| Whole pages | 19 | 19 | about 2,900 |
| 800 tokens | 19 | 18 | about 3,050 |

- **Reason:** no test reaches 20. Whole pages and bigger chunks also give Gemini about 70% more text to read.
- **Not decided yet:** one chunk per page. See the work log of 2026-12-30.

### D44. Show only one chunk per page
- **Date:** 2026-12-30
- **Decided by:** Claude suggested it, student agreed
- **Reason:** It can never lose a right page, because it only removes repeats of the same page. It finds 19 of 30 instead of 17 with the same amount of text, and needs no extra model.
- **An exception to the rule in D42:** 19 is below 20. The rule protects against luck, and here the gain does not depend on luck.
- **Known weak point:** only one piece of each page is kept. In Step 4 we test giving Gemini the whole page.

### D45. Mark which page each part of a chunk came from
- **Date:** 2026-12-30
- **Decided by:** Student. The student said a chunk should show the page its text is really on, Claude turned this into three options, and the student chose this one
- **What:** when we send a chunk to Gemini in Step 4, the lines shared from the page before get that page's number, and the rest gets its own page number.
- **Reason:** 1,199 of the 3,038 chunks start with lines from the page before, so one page number for each chunk can be wrong. The marks are not used in the search, so the search scores stay valid.
- **Also considered:** no longer sharing lines between pages (cuts sentences and tables that continue on the next page, and the search must be measured again), and giving Gemini the whole page (the shared lines are not on that page, so the answer could be lost).
- **Not tested yet:** if Gemini uses the marks and gives the right page. We test this in Step 4 part 3.

### D46. How to test whether the user needs to choose a company
- **Date:** 2026-12-30
- **Decided by:** Claude suggested, student agreed
- **To test:** 5a search only in the right company's report (a filter), 5b questions without the company name, with and without the filter, 5c word search with the filter.
- **Rules, set before seeing any score:** the app asks the user to choose a company if the filter finds at least 3 more of the questions without names. If not, choosing is optional. Word search is added only if it finds at least 3 more than the filter alone.
- **Reason for 5b:** all 30 questions name the company, so they cannot show what happens when a user leaves the name out.
- **Reason for 5c:** word search was dropped in D37 because it often found the wrong company, and a filter removes that problem.

### D47. The app asks the user to choose a company
- **Date:** 2026-12-30
- **Decided by:** the rule in D46, which the student agreed to before seeing any score
- **Reason:** for questions without a company name, the best score is 7 of 30 when searching all reports and 14 when searching only the right one. That is 7 more, and the rule asked for at least 3.
- **When the question names the company:** the filter changes nothing (19 and 19).
- **Also considered:** making the choice optional.

### D48. Also test giving Gemini the name of the chosen company
- **Date:** 2026-12-30
- **Decided by:** Claude suggested, student agreed
- **Reason:** in the right report we find 19 of 30 with company names and only 14 without. If the user chooses a company, the app knows the name and can give it to Gemini.
- **Rule, set before seeing any score:** use it if the best score is 17 or more.

### D49. Give Gemini the name of the chosen company
- **Date:** 2026-12-30
- **Decided by:** the rule in D48, which the student agreed to before seeing any score
- **Reason:** the best score goes from 14 to 17 of 30, and the rule asked for 17.
- **How sure we are:** not very. 17 is exactly on the limit. With Replace it gains 9 questions and loses 6, so part of the difference can be luck. We check it again on the new questions in part 6.

### D50. Combine word search with search by meaning, using the shared ranking
- **Date:** 2026-12-30
- **Decided by:** the rule in D46, which the student agreed to before seeing any score
- **Replaces:** D37. What changed since then: we search only the chosen company's report, and Gemini rewrites the question first.
- **Reason:** right page in the best 5, out of 30 questions, with the company name given to Gemini:

| Search | Replace | Add |
|---|---|---|
| Meaning only | 17 | 16 |
| Words only | 18 | 16 |
| Fixed places (3 + 2) | 15 | 17 |
| Shared ranking | 22 | 20 |

- **Rule:** at least 20. The shared ranking passes, fixed places do not.
- **How sure we are:** it loses no question that search by meaning found, and with two other sets of rewritten questions (Replace) it finds 21 and 21. But we tried several ways on the same 30 questions, so we check it on the new questions in part 6.

### D51. How to check the search on the 21 new questions
- **Date:** 2026-12-30
- **Decided by:** Claude suggested, student agreed
- **Rules, set before seeing any score:**
  1. The result of 22 of 30 holds if the new score is 12 or more of 21.
  2. Keep the shared ranking, unless search by meaning alone finds more of the new questions.
  3. For Replace or Add, take the higher total over all 51 questions. If equal, take Replace.
  4. No changes to the search after this check.

### D52. Use search by meaning only, with Replace
- **Date:** 2026-12-30
- **Decided by:** the rules in D51
- **Replaces:** D50 (shared ranking with word search)
- **Reason:** right page in the best 5:

| Search | Old questions (30) | New questions (21) | Total (51) |
|---|---|---|---|
| Meaning only, Replace | 17 | 12 | 29 |
| Meaning only, Add | 16 | 13 | 29 |
| Shared ranking, Replace | 22 | 11 | 33 |
| Shared ranking, Add | 20 | 11 | 31 |

- **Rule 1:** the shared ranking finds 11, below 12, so the result of 22 of 30 does not hold.
- **Rule 2:** search by meaning alone finds 12 and 13, more than 11 and 11.
- **Rule 3:** 29 and 29, so Replace.
- **How sure we are:** the differences on the new questions are 1 or 2 questions, which can be luck. Over all 51 questions the shared ranking still finds more (33), but it was chosen because of its score on the first 30, so that total is not a fair comparison.
- **What stays:** Qwen, the chosen company, the company name for Gemini, rewriting, and one chunk per page.

### D53. Send whole pages to Gemini, not chunks
- **Date:** 2026-12-30
- **Decided by:** Claude suggested, student agreed
- **Replaces:** D45 (mark which page each part of a chunk came from)
- **Reason:** each page has only its own text, so its page number is always right. And Gemini sees the whole page: the chunk we find holds on average only 77% to 82% of the words of the evidence.
- **Known weak point:** a chunk can be found because of a sentence from the page before. That page is then not sent, unless it is found too.

### D54. Start with 10 pages, and test 5, 10 and 20 pages in Step 5
- **Date:** 2026-12-30
- **Decided by:** Claude suggested, student agreed
- **Reason:** to compare answers fairly, we first need rules for marking an answer right or wrong, and those are made in Step 5. 10 is in the middle: the right page is in the best 10 for 34 of the 51 questions.
- **Also considered:** testing it in Step 4, which was the plan before.

### D55. Use the strict prompt
- **Date:** 2026-12-30
- **Decided by:** a rule that Claude set before seeing any answer
- **What:** the prompt now says to use only the pages, not to use other knowledge, and to write "not found" if the answer is not there.
- **Rule:** in the tests without the answer it never answers from memory, and with the right pages it answers at least as many questions as the old prompt.
- **Result:** with the right pages 6 of 6 (old prompt also 6 of 6). Without them "not found" 6 of 6. Questions with no answer in the report: "not found" 4 of 4.
- **What this does not show:** the old prompt did not answer from memory in this run either, so we have no proof that the strict rules are what stops it. Their clear gain is the fixed words "not found", which our code can recognise.
- **Not tested yet:** if the rules are too strict for harder questions that need a calculation. Step 5 measures this.

### D56. Ask for one page, and check it with our own code
- **Date:** 2026-12-30
- **Decided by:** a rule that Claude set before seeing any answer, shown to the student
- **What:** Gemini writes its reply on two lines (`Answer:` and `Page:`). Our code checks that we sent this page, and that every number of the answer is on it.
- **Rule:** all 6 answers are right, and all 6 pages have the number.
- **Result:** asked three times each, 18 of 18 answers are right and 18 of 18 pages have the number. In 4b, 7 of the 23 pages it named did not.
- **The check is a warning, not proof of a mistake:** numbers that are rounded or calculated are not on the page either.

### D57. Use the numbers Gemini reads from the pie chart
- **Date:** 2026-12-30
- **Decided by:** a rule that Claude set before seeing any reply. The idea to add the numbers if they are right was already in the plan (Step 4, part 4d)
- **What:** Gemini reads the pie chart on American Express page 6 from a picture of the page, and our app may use these numbers.
- **Rule:** in all 3 rounds it reads the 4 percentages right, and it does not make up a number for the 4 slices that have a name but no number.
- **Result:** 4 of 4 right in all 3 rounds, and no made-up numbers. Claude read the right numbers from the student's screenshot of the chart before asking Gemini, and the dollar amounts on pages 50, 56, 59 and 62 give the same percentages after rounding (35.6, 32.2, 18.1 and 13.8).
- **What this does not show:** it is one clear chart with printed numbers. Charts without printed numbers are not tested.
- **Not decided yet:** where to save the numbers. Claude suggests a separate small file, because changing the text of page 6 also changes 4 of the 7 chunks of pages 5 to 7, and their saved embeddings would no longer match.

### D58. Save the chart numbers in a separate file, and put the Gemini code in its own file
- **Date:** 2026-12-30
- **Decided by:** the student agreed with Claude's suggestion
- **What:** the chart numbers go into `data/chart_numbers.json`, and the code adds them when it sends that page to Gemini. This answers the open question of D57. The code that connects to Gemini and tries again when it is busy goes into `learning/gemini.py`, and both `rewrite.py` and `answer.py` use it.
- **Reason:** the saved embeddings keep matching their chunks, and the code for trying again is written only once.
- **Also considered:** adding the chart numbers to the page text in `data/pages.json`. Then the embeddings of 4 chunks would have to be made again.

### D59. Split the answer code into three small files
- **Date:** 2026-12-31
- **Decided by:** the student agreed with Claude's suggestion
- **What:** `report_pages.py` (load and join the pages), `check_reply.py` (read and check Gemini's reply) and `answer.py` (write the prompt and ask). Each file gets its tests before the next one is started.
- **Reason:** one file would have four jobs. Small files are easier to read and test.
- **Also considered:** one `answer.py`, as in the plan before.

### D60. Say it clearly when an answer has no numbers to check
- **Date:** 2026-12-31
- **Decided by:** the student, after Claude suggested it
- **What:** when an answer has no numbers, our check says "NO NUMBERS: read the page yourself" instead of "OK".
- **Reason:** in notebook 20 it said "OK" for two wrong answers that have no numbers, so nothing was checked.
- **What this does not solve:** the check still cannot tell if an answer in words is right.

### D61. Marking rules for the answers
- **Date:** 2026-12-31
- **Decided by:** the student agreed with Claude's first version
- **What:** an answer is right, partly right, wrong or not found.
  1. Mark what the question asks for. Different words and true extra details are fine.
  2. Numbers printed in the report must be the same. Rounding is fine.
  3. Calculated numbers may differ by one step in the last digit.
  4. A right conclusion with wrong numbers is partly right.
  5. "This is not a useful measure" is right only if the correct answer says so too.
  6. "Not found" is right if the report has no answer. If it has one, "not found" is counted separately.
  7. If FinanceBench does not match the report, the report wins, and we write down the page that proves it.
- **Two scores:** one with the original FinanceBench answers and one with our corrections, because we mostly notice mistakes in FinanceBench when our app disagrees with it.

### D62. Claude marks the answers blind, and the student checks 10
- **Date:** 2026-12-31
- **Decided by:** the student agreed with Claude's suggestion
- **What:** Claude marks with the rules of D61 and looks in the report when unsure. The answers of the different tests are mixed, and Claude does not see which is which until all are marked. The student marks 10 answers before seeing Claude's marks. If they differ a lot, we stop and fix the rules.
- **Reason:** the Groq judge changed its marks for the same answers, so it cannot show small differences between tests. Claude is an AI model too, so a person checks some of its marks.
- **Also considered:** letting the Groq judge mark as well and looking again where the marks differ. With 100 requests a day this takes two days.

### D63. Rule for choosing 5, 10 or 20 pages
- **Date:** 2026-12-31
- **Decided by:** the student agreed with Claude's suggestion, before any answer was seen
- **What:** we keep 10 pages, unless 5 or 20 pages gives at least 4 more right answers out of 51, no more wrong answers than 10 pages, and "not found" for all 6 questions with no answer. If the result is close, we repeat the test.
- **Reason:** answers change a little by chance. The number 4 is Claude's judgement, not a calculated limit.

### D64. Marking rule 8: the reason in a yes/no question
- **Date:** 2026-12-31
- **Decided by:** the student agreed with Claude's suggestion
- **What:** for a yes/no question, the reason may be different from the one of FinanceBench, as long as it is true. This is added to the rules of D61.
- **Reason:** the student and Claude marked the CVS Health answer differently, because the rules did not say what to do.

### D65. Fix the prompt and repeat the test before choosing the number of pages
- **Date:** 2026-12-31
- **Decided by:** the student agreed with Claude's suggestion
- **What:** 20 pages gave the most right answers, but it did not pass the third part of D63. So we change the end of the prompt, ask 20 questions with no answer instead of 6, and repeat the 51 questions with 10 and 20 pages. The rule of D63 stays the same and is applied to the repeat. A reply that says in other words that the report does not have the answer counts as "not found".
- **Also considered:** choosing 20 pages now. That would mean changing the rule after seeing the result.

### D66. Send Gemini 20 pages
- **Date:** 2026-12-31
- **Decided by:** the student agreed with Claude's suggestion
- **What:** the app sends the best 20 pages instead of 10. This replaces D54.
- **Reason:** in both runs 20 pages gave at least 4 more right answers (37 against 28, and 36 against 32) and not more wrong ones.
- **We changed the rule after seeing the result:** by the exact words of D63 we would keep 10 pages, because 20 pages did not give "not found" for one question with no answer. 10 pages fails at the same question, so in the repeat 20 pages is not worse at this. The third part of the rule should have compared the two.
- **Not solved:** Gemini mixes up 2010 and 2020 with all three prompts we tried.

### D67. New answer prompt, and try again after too many requests
- **Date:** 2026-12-31
- **Decided by:** the student agreed with Claude's suggestion
- **What:** `answer.py` uses the prompt of notebook 23, which has no example line that Gemini can copy. `gemini.py` also waits and tries again after error 429 (too many requests or too much text in a minute), 30 seconds each time. Other errors, such as a wrong key, still stop at once.
- **Reason:** Gemini copied a line of the old prompt once, and error 429 stopped notebook 23.
- **Not proven:** that the new prompt is better. Its scores are about the same, and copying was rare with the old one.

### D68. Test a calculator that Gemini can use
- **Date:** 2027-01-01
- **Decided by:** the student's idea, Claude checked it and the student agreed to the test
- **What:** test a small Python calculator as a tool for Gemini, in notebook 26.
- **Reason:** 9 of 18 calculations by Gemini in notebook 25 were wrong, although it had named the numbers itself.
- **Also considered:** Gemini picks the numbers and our code calculates afterwards (Claude's earlier plan). But then Gemini writes its conclusion before it knows the result. Python's `eval` for the calculator was ruled out, because it runs any code it is given.
- **Rule, set before the test:** keep it if there are no arithmetic mistakes, at least 25 of 39 answers are right, and the American Express questions stay right (6 of 6).

### D69. Marking rule 9: another common formula also counts
- **Date:** 2027-01-01
- **Decided by:** the student agreed with Claude's suggestion
- **What:** if the question does not say which formula to use, another common formula also counts, as long as the answer shows it and uses it correctly. The rule counts for all prompts. It adds to the rules of D61 and D64.
- **Reason:** FinanceBench does not always use the same formula. No single formula for inventory turnover gives its answer for both Johnson & Johnson and AES.
- **We made this rule after seeing the results:** with it, the 39 answers of notebooks 25 and 26 have 24 right (old prompt), 20 ("calculate it" prompt) and 28 (calculator). Without it, 22, 19 and 22. So it helps the calculator most. The calculator still fails part 3 of D68.
- **Not changed:** the marks saved for notebooks 25 and 26 follow the old rules.

### D70. Test the calculator with a line about banks, also on companies we never used
- **Date:** 2027-01-01
- **Decided by:** the student agreed with Claude's plan
- **What:** notebook 27 adds one line to the prompt: for a bank or a bank holding company, gross margin and operating margin are not useful. It is tested on the 13 old questions and on 5 new ones about JPMorgan, PayPal and Adobe.
- **Reason:** the student pointed out that we may be overfitting to one case. The line was written because of American Express, so it has to work for other companies too.
- **Rule, set before the test:** keep the calculator if (1) there are no arithmetic mistakes, (2) American Express is right 6 of 6 times and JPMorgan at least 5 of 6, (3) PayPal and Adobe never get a wrong "not useful", (4) at least 28 of the 39 old answers are right and the new questions do no worse than with the app's prompt, and (5) on all 51 questions it gets at least 3 more right than the app's prompt.
- **Cost:** these three reports can no longer be used for the final test.

### D71. Leave the calculator out of the app
- **Date:** 2027-01-01
- **Decided by:** the student agreed with Claude's suggestion
- **What:** the app keeps its prompt and gets no calculator. Next we plan a test of a year check in our own code.
- **Reason:** the calculator did not pass part 4 of D70. It removed the arithmetic mistakes, but the gain in right answers is small at best (25 to 28 of 39, against 24), and it uses almost 3 times as many requests.
- **Not proven:** that the calculator makes answers worse. The new questions gave 12 against 13 of 15, which is too close to tell.

### D72. Test a year check in our own code
- **Date:** 2027-01-01
- **Decided by:** the student agreed with Claude's plan
- **What:** notebook 28 tests if our code can warn when the year in the question is missing, (A) on the page that Gemini names or (B) on all 20 pages. "FY22" is read as 2022.
- **Reason:** Gemini gave the net income of 2020 when we asked for 2010. Such an answer looks correct.
- **Rule, set before the test:** add it to the app if one version warns on at most 5% of the right answers and catches at least 80% of the answers with a wrong year. With fewer than 5 wrong-year answers we cannot judge the second part.

### D73. Leave the year check out for now, and write new questions next
- **Date:** 2027-01-01
- **Decided by:** the student agreed with Claude's suggestion
- **What:** the app gets no year check now. We stop improving on the 51 questions and go to Step 5 part 5. There we measure version A of the year check again.
- **Reason:** neither version passed the rule of D72. And we have looked at the 51 questions so often that we could fit the app to them.
- **Also considered:** adding version A anyway, because 5.4% is close to 5%. That would mean changing the limit after seeing the result.

### D74. Write 16 new questions
- **Date:** 2027-01-01
- **Decided by:** the student agreed with Claude's plan, and asked for edge cases and new areas
- **What:** 6 questions about new areas, 6 edge cases and 4 with no answer in the report, all on the 12 reports of the app. The student writes 4 and Claude 12, and the student checks 3 of Claude's. All answers are written down before the app sees the questions. Each question is asked 3 times.
- **Reason:** 20 of our 51 questions are about margins and ratios, and 39 need only one page. None is about employees, cyber attacks, auditors, pensions, share buybacks, buildings or competition (a rough count, by searching for words).
- **Expected, written down before the test:** 8 or 9 of the 12 questions with an answer are right. If it is fewer than 7, or if fewer than 3 of the 4 questions with no answer get "not found", we look for the cause before the final test.

### D75. Claude writes all 16 questions, and the student checks some answers
- **Date:** 2027-01-01
- **Decided by:** the student asked Claude to write them, because financial questions are difficult for them
- **What:** this replaces the part of D74 where the student writes 4 questions. Claude asks the student to check 4 answers in the reports.
- **Risk:** Claude writes the questions, knows the weak points of the app, and also marks the answers. The check by the student and writing the answers down first make this risk smaller, but do not remove it.

### D76. Test word search again, now with 20 pages
- **Date:** 2027-01-02
- **Decided by:** the student agreed with Claude's plan
- **What:** compare three ways to fill the 20 pages: A) 20 by meaning (now), B) 15 by meaning and 5 by words, C) both searches in one shared ranking. We count how often the right page is found, on the 63 old questions that have an answer and on 20 new questions that are written down first.
- **Rule, set before any result:** switch only if B or C finds at least 3 more of the 63 old questions than A, and at least as many of the 20 new ones. If both pass, take the one that finds more in total. If we switch, we still check that the answers get better too.
- **Reason:** both misses in notebook 29 come from the search. Word search was dropped in D52, but that was measured with only the best 5 pages.
- **Also considered:** fixing only the two PepsiCo questions. That would fit the app to questions we already know.

### D77. Keep the search by meaning, and fix the number check next
- **Date:** 2027-01-02
- **Decided by:** the student agreed with Claude's suggestion
- **What:** the app keeps sending the best 20 pages by meaning, without word search. Next we look at the number check in `check_reply.py`.
- **Reason:** word search found 2 and 1 more of the 63 old questions, and the rule of D76 asked for 3. The number check warned on 10 of 31 right answers in notebook 29.
- **Also considered:** switching to B (15 by meaning, 5 by words), because it won 3 questions and lost none. That would mean changing the rule after seeing the result.

### D78. How we test a better number check
- **Date:** 2027-01-02
- **Decided by:** the student agreed with Claude's plan
- **What:** compare three versions. A) look only on the page that Gemini names (now). B) look on all 20 pages, and read "FY20" as the year 2020. C) like B, but also accept a number that our code can calculate from two other numbers in the answer.
- **Rule, set before any result:** a version must warn on at most 10% of our 105 right answers that name a page, and catch at least 90% of planted mistakes (right answers where the code changes one digit). If more than one passes, take the simplest. If none passes, keep A and look at why.
- **Reason:** A warned on 10 of 31 right answers in notebook 29. Looking on more pages should warn less, but it can miss more mistakes, so we measure both.
- **Limit:** a real number from the wrong row of a table is on the page, so no version can notice it.

### D79. One last test for a better number check, on new answers
- **Date:** 2027-01-02
- **Decided by:** the student agreed with Claude's plan
- **What:** version E. Long numbers (4 digits or more) and numbers with a decimal point may be on any of the 20 pages. Short whole numbers must be on the named page or in the question. Numbers that our code can calculate from two other numbers in the answer are accepted.
- **Tested on:** the 20 questions of notebook 30, which Gemini has not answered yet, each asked 2 times, and the 25 right answers of notebook 27 about JPMorgan, PayPal and Adobe. E was not made with these answers.
- **Rule, set before any result:** the same as D78: warn on at most 10% of the right answers, and catch at least 90% of the planted mistakes. If E fails, we keep A and move on.
- **Reason:** no version passed in notebook 31. A version made after seeing the answers needs other answers for a fair test.

### D80. The final test, on companies that we never used
- **Date:** 2027-01-02
- **Decided by:** the student agreed with the plan and asked Claude to do all five steps. Claude changed the number of reports
- **What:** one random annual report from each of the 16 companies in FinanceBench that we never used, with all 18 FinanceBench questions about them. The app is locked at commit `872a129`. Each question is asked 3 times.
- **Changed from the plan:** the plan said about 5 reports. Most unused reports have only one question, so that would give about 6 questions, too few for a score.
- **Rules, set before any answer:** the 9 marking rules we already have. The main score is the number of questions that are right all 3 times. The number of right answers of 54 is shown too. For the two Ulta Beauty questions the right answer is "none", and "not found" does not count as right there. There is no pass mark, because this is a measurement and not a choice. After the test we do not change the app and run these questions again.
- **What Claude expects:** 11 or 12 of 18 right. About 6 of the 7 simple questions and about half of the 11 questions that need a calculation, because Gemini often calculated wrongly before.
- **Also considered:** all 43 unused questions about these companies. Using only 18 keeps the other 25 unseen for a later test.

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
- Looked back at Step 1. The student explained its purpose and asked whether an AI model could read the pictures.
- Looked at the five pages with large pictures. Three are line graphs with their numbers in a table on the same page, and those tables are in our saved text. One is a diagram with no numbers. Only the pie chart on American Express page 6 has numbers that are missing from that page's text. None of the 30 test questions uses any of these five pages as evidence.
- Claude suggested trying an AI model on the pie chart in Step 4, after the AI model is connected in the app. Not decided yet.
- Added the picture-reading experiment to Step 4 of the plan (D26).
- Claude measured the pages with the planned search model's own way of counting text (tokens). The model reads at most 512 tokens at once, and 691 of the 1,230 pages are longer than that. The middle page length is 570 and the longest is 1,365 (American Express page 38). So with one page as one piece, this model would not see the end of more than half the pages. How much this harms the search has not been tested.
- Showed the student the smaller steps of Step 2. Waiting for agreement before starting.

### 2026-12-25

**Done**
- The student agreed with the smaller steps of Step 2. Started part 1: look at how long the pages are.
- The student counted the words on every page in `notebooks/03_page_lengths.ipynb`: shortest 0, longest 1,104, average 430. The student also checked the median without being asked, because very long pages can pull the average up. It is 420.5, close to the average, so that has not happened much here.
- The student added matplotlib 3.11.2 for charts and drew a histogram of the page lengths. The largest group is 200 to 299 words (271 pages), and 984 of the 1,230 pages (80%) have 200 to 699 words.
- Claude checked the groups by report. PepsiCo has 174 of the 271 pages in the largest group.
- The student read the 13 pages with fewer than 30 words and found that the 7 pages with more than 1,000 words are all from American Express. Claude checked that those 7 pages are all in its "Risk Factors" section.
- The student noticed that some short pages only make sense together with the text around them. Claude checked PepsiCo pages 217 and 395: both start in the middle of a sentence from the page before.
- Rough check: 252 of the 1,229 pages with text start with a small letter, so they probably start in the middle of a sentence. The real number could be higher or lower.
- Changed the plan because of this: in part 3, neighbouring pieces will also share a few lines from one page to the next. Whether this helps the search will be tested in Step 3.
- Part 1 of Step 2 is done.
- The student explained why each chunk keeps its report name and page: different reports have similar text. Claude checked, and "net income", "total assets" and "net cash provided by operating activities" each appear in all five reports.

### 2026-12-26

**Done**
- The student wrote `split_by_page` in `learning/splitter.py` (one page = one chunk, blank pages skipped) and a test for it in `tests/test_splitter.py`. The student filled in the expected numbers. All 10 tests pass. On the real pages it gives 1,229 chunks. Part 2 of Step 2 is done.
- Claude measured how many tokens the search model makes from our words. On pages with at least 100 words, the middle value is about 1.3 tokens per word, and the highest is 2.6 (American Express page 169). So a limit counted in words would not be safe for every page, and part 3 will count tokens.
- Ran all the tests again before starting part 3: 10 of 10 pass. Claude also checked that the new test can fail, using two copies of `splitter.py` broken on purpose outside the project. It failed when blank pages were kept (3 chunks instead of 2) and when the page numbers were one too low (2 instead of 3).
- The student asked for a check of whether part 2 was really done, not only whether the tests pass. Claude checked the 1,229 whole-page chunks:
  - Passed: every page with text has a chunk, every chunk has its own report and page label, no two chunks have the same text, and the pages for all 35 pieces of evidence are there.
  - Small issue: two chunks have almost no content (Boeing page 58, which only has its page number, and American Express page 237, "SCHEDULE B RESERVED").
  - Main limit: 691 chunks are too long for the search model, so it would miss about 24% of all the text. 27 of the 35 pieces of evidence are on pages that are too long. This does not show that the evidence itself is in the part that gets missed. Part 3 deals with this.
- The student agreed that part 2 is done and asked to start part 3 (smaller chunks).
- Problem: VS Code warned that `transformers` could not be found in the new notebook. The library was installed, but the notebook had no Python (kernel) selected. The student selected the project's `.venv`.
- Compared words and tokens on real pages. Boeing page 59 (a table) has 376 words but 730 tokens. American Express page 38 (paragraphs) has 1,104 words and 1,363 tokens. Tables use many more tokens per word, so chunk size will be measured in tokens, not words.
- The student ran the token examples and predicted "6 or 7" tokens for "Goodwill was $1,158 million". The result is 7. Part 3a is done.
- Claude tested a way of cutting a page into parts, line by line, with at most 400 tokens in each. On Boeing page 59 it gives two parts (384 and 346 tokens) and loses no text. The longest single line in all five reports is 69 tokens, so a line is never too big for a part. The 400 is a starting guess, not a tested choice.
- The student cut Boeing page 59 into two parts (384 and 346 tokens) and noticed that the cut separates the heading "Cash flows - investing activities:" from its rows.
- Found a second problem: the second part has no years, company name, table title or "Dollars in millions", because these are only at the top of the page. Sharing a few lines should fix the heading, but not this. Added it to part 4 of the plan.
- The student added sharing 3 lines between the two parts of Boeing page 59, and correctly predicted that it would fix the lost section title but not the lost years. The parts now have 384 and 380 tokens.
- Before sharing lines between pages, Claude checked how pages end. On 1,165 of the 1,229 pages with text, at least one of the last 3 lines is blank, and on 910 the last line with text is only a page number. So taking the last 3 lines as they are would mostly share nothing useful. Blank lines and page numbers need to be left out first.
- The student saw that the last 3 lines of PepsiCo page 216 are two empty lines and a page number, and suggested checking for symbols, but doubted it because a symbol does not always have meaning. This led to the rule "the line must contain a letter".
- Claude compared rules on the 1,229 pages with text. Counted pages where all 3 shared lines contain words and none is a repeated line from the bottom of the page: no rule 48, not empty 116, not empty and not only a number 933, contains a letter 1,014. With no rule, 831 pages would share nothing useful at all.
- Known limit: 187 PepsiCo pages end with the same line ("PepsiCo Pension Equalization Plan - 409A Program"), which contains letters, so one of the 3 shared lines is wasted on those pages.
- The student wrote `has_letters` and `get_useful_lines` in the notebook. On PepsiCo page 216 they now pick the 3 lines with the unfinished sentence.
- The student explained that using this rule to clean whole pages would lose important details. Claude checked: at least 226 table rows on 119 pages have two or more numbers and no letters, for example the years "2022 2021 2020" on PepsiCo page 62. So the rule is used only to choose which lines to share, and never to remove text.
- The student joined the last 3 useful lines of PepsiCo page 216 to page 217, and the whole sentence can now be read in one chunk.
- The student asked about the other direction: page 216 still ends in the middle of its sentence. Sharing in one direction puts the whole sentence in the chunk for page 217, as long as enough lines are shared. Sharing in both directions would repeat more text, and has not been tested.
- Rough check on the 252 pages that start with a small letter: 3 shared lines include the start of the sentence on 172 pages (68%), 4 lines on 206 (82%), 5 lines on 221 (88%), 6 lines on 235 (93%) and 8 lines on 243 (96%). Full stops in the middle of a sentence, such as in "Inc.", can make these numbers too high.
- Known risk: a chunk can now hold a few lines from the page before its label, so a page number shown to the user could be one page too late. To check in Step 4.
- Claude tested the full splitting code privately on all the reports, with at most 400 tokens per chunk. With 5 shared lines there are 3,033 chunks and about 44% repeated text. With 3 shared lines there are 2,733 chunks and about 24%. No chunk is over 400 tokens in either case. The student has not run this yet.
- The student asked how the tokenizer, the search, vector databases and token limits work. Claude checked our search model: its tokenizer type is WordPiece, its limit is 512 tokens, and it turns each text into 384 numbers. Comparing one question with 3,033 made-up lists of 384 numbers took under a millisecond with NumPy, so a vector database may not be needed for speed. Added this to part 2 of Step 3.
- Small demonstration of searching by meaning, with one question about profit and four sentences. The best match shared no words with the question. But a sentence about net income scored the same (0.60) as one about offices in Seattle, so this search can make mistakes. Four sentences are too few to judge it.
- The student turned the cutting code into the function `split_lines`. With 5 shared lines, Boeing page 59 gives three parts (384, 395 and 126 tokens).
- Claude ran the student's functions, plus the next piece of code, on all the reports before giving it to the student: 3,033 chunks, none over 400 tokens, all 1,229 pages with text are covered, and no line of text is lost. Six chunks add almost nothing new, for example only a page number after the shared lines. That is few enough to leave.
- The student wrote `split_by_size` and ran it on all five reports in the notebook: 3,033 chunks, the same number as in Claude's test. The student explained that shared lines must be emptied when a new report starts, because AMD's first page would otherwise get Amcor's last lines.
- Claude prepared two checks for the student to run (chunk size and missing lines) and tried them on chunks broken on purpose. With the last chunk of each long page thrown away, the size check still passed, but the missing-lines check found 11,669 missing lines. So both checks are needed.
- The student ran both checks on the 3,033 chunks: the longest has 400 tokens, the shortest 44, and no lines are missing. Part 3d of Step 2 is done.
- The student wrote `learning/token_counter.py`, which counts tokens with the search model's own tokenizer, and a test for it. All 11 tests pass. The tests now take about 12 seconds, up from about 1 second, because the tokenizer has to load.
- Claude put the student's notebook functions together in one file outside the project and ran it on all the reports. It gives the same results as the notebook: 1,229 whole-page chunks and 3,033 smaller chunks.
- The student moved the splitting functions into `learning/splitter.py`. All 11 tests pass.
- The student said they felt lost when asked which tests to write next. Went back to the big picture before continuing.
- Went through `split_lines` with a small example of packing boxes. The student worked out the last step and the final boxes correctly (AB, CD, E). Claude ran the same example through the real function and got the same result.
- The student worked out the same example with 1 shared line: four boxes (AB, BC, CD, DE), because the copies take up space. This matches the real function.
- The student added a test that every chunk from `split_by_size` fits the limit, and explained why the test uses `max_tokens` and not the number 400. All 12 tests pass. Claude checked that the test fails on a copy of the code that forgets to count the shared lines.
- Committed the splitting code, the token counter, the tests, both notebooks, the plan and this log.
- The student asked Claude to finish part 3, so Claude wrote the last test, `test_split_by_size_keeps_every_line`. It fails on a copy of the code that forgets to save the last chunk. All 13 tests pass.
- Reviewed part 3 on the five reports: 3,033 chunks, the longest has 400 tokens, no missing lines, all 1,229 pages with text are covered, the first chunk of each report starts with that report's own text, and the pages for all 35 pieces of evidence have chunks. Part 3 of Step 2 is done.
- Still open after part 3: years can be separated from their numbers (part 4), two behaviours have no automatic test yet (part 5), and the chunk size and number of shared lines are guesses (Step 3).
- Committed the last test, the plan and this log, and uploaded all the work on splitting to GitHub.
- Before planning part 4, Claude made a rough count of table chunks without years. A line counts as a table row if it has at least two numbers separated by wide gaps, and a chunk counts as a table chunk if it has 5 or more such rows. Of 370 table chunks, 50 (about 14%) have no year in them. For 40 of these, a line with the years is on the same page. The problem affects 9 of the 29 different pages that hold evidence for the test questions. Whether it causes wrong answers has not been tested.
- Showed the student the smaller steps of part 4. Waiting for agreement before starting.
- Started part 4a. The student noted that values in a table row have gaps between them, and that a table can also have title lines with only text. This gives the rule: a line is a table row if it has at least two numbers separated by wide gaps, and title lines are not counted.
- Claude tested a simple version of this rule on all pages. It gives nearly the same counts as the first rough rule: 387 table chunks, 47 without a year (before: 370 and 50). Known limits: it misses rows with only one number, such as Boeing's "Dividends paid", and it wrongly accepts a few ordinary sentences that have wide gaps.
- Problem: the new notebook gave `ModuleNotFoundError: No module named splitter`. The cause was a typo: `os.chdir("...")` with three dots, which on this laptop stays in the same folder without an error. It should be two dots. Python also remembers the failed folder, so the notebook has to be restarted after the fix.
- The student fixed both typos and renamed the notebook to `05_tables_in_chunks.ipynb`. The table row rule gives the expected answer on all four example lines. The student explained why it misses "Dividends paid": the row has only one number. Part 4a is done.

### 2026-12-27

**Done**
- The student found the table chunks in the notebook: 387 of 3,033, the same as in Claude's test.
- The student suggested looking for the years in the top row of the table, where the column names are. Claude compared this with only checking whether a year appears anywhere in the chunk. 47 table chunks have no year at all, and 90 have no row with at least two years. The student's idea finds real cases that the simple check misses: on Amcor page 30, the table has lost its years, but a sentence below it mentions 2023.
- The 90 also includes tables that are fine, because they give the year in another way, such as "December 31, 2022" on its own row. So the real number is probably between 47 and 90. This was judged from 8 examples, not from all of them.
- The student ran both checks in the notebook and got 47 and 90, the same as in Claude's test. The student also explained why the check says False for rows with only one year each.
- The student asked whether a normal number could be mistaken for a year. Claude tested this on the 387 table chunks: no year was found inside a longer number, and a stricter check gives the same 47 and 90. The reports write such numbers with a comma (26 numbers look like 2,0xx), so they do not match. A number without a comma that stands alone could still fool the check, and not every line was read.
- Correction: the earlier entry said the real number is probably between 47 and 90. That upper limit is not safe. 60 other table chunks pass the check only because of lines where the years are not in separate columns, such as a sentence or a note that mentions two years. Some of these have lost their column years (for example PepsiCo page 67), and others are fine. So the real number could be above 90. The 47 chunks with no year at all are the clearest cases.
- The student looked at two of the 47 chunks (Amcor pages 52 and 53) and could not tell which year each number belongs to. The student said an AI model could mix up the years. This has not been tested yet.
- Claude checked where the years went for the 47 chunks. For 39 of them, a line with at least two years is on the same page. For 38 of these it is a row of column names above the chunk, and for Amcor pages 52 and 53 it is in the chunk just before. The other 8 have no such line on their page, and have not been looked at one by one.
- The student counted in the notebook that 39 of the 47 chunks have a line with years on their page, the same as in Claude's test. Part 4b is done.
- The student suggested a fix: copy the first couple of lines of the page into the next chunk. Claude tested this idea, and copying only the latest line with at least two years, on all the reports outside the project. Results (table chunks with no year / extra text compared with now):
  - Now: 47 / 0%
  - First 2 lines: 44 / 6.9%
  - First 5 lines: 19 / 30.2%
  - First 8 lines: 14 / 87.2%, and some chunks go over the 400-token limit
  - Only the latest line with years: 7 / 1.2%
- All of these versions keep every line. The first 2 lines are usually the company name and the title, and the years come a little later (within the first 5 lines for 30 of the 39 chunks). Copying the first lines has one advantage: it also keeps the table title and the units.
- Not checked yet: whether the copied line always belongs to the right table. Claude recommended copying only the line with years. Waiting for the student's agreement.
- The student agreed to start part 4c with the recommended fix (see D28).
- For a page with two tables, the student suggested copying the first line with years, because it has the most years. Explained that the rows after the cut belong to the second table, so the latest line with years is the one to copy.
- Claude ran the new cutting function on all the reports before giving it to the student: 3,057 chunks, no chunk over 400 tokens, and 7 table chunks with no year (before: 47). On Amcor page 52, the second part now starts with "As of June 30, 2023 2022".
- The student added the new cutting function to the notebook and tried it on Amcor page 52. The second part now starts with the years, and the student read the right value from it: total liabilities of 12,913 for 2023. Part 4c-1 is done.
- The student explained that a chunk would go over 400 tokens if the years were copied after counting the tokens. Claude tested this on all the reports: 121 of 3,033 chunks would be over 400, and the longest would have 456.
- Claude ran the next notebook cells before giving them to the student: 3,057 chunks, 401 table chunks, 7 with no year.
- Still to check in part 4c-3: in about 32 table chunks, the copied line is not a row of column names but another line with two years, such as a sentence. It is not known yet how many of these are wrong.
- The student ran the new cutting on all five reports in the notebook and got the same numbers as Claude: 3,057 chunks, 401 table chunks, 7 with no year. The student explained that there are more chunks because the copied lines take up space. Part 4c-2 is done.
- Claude read the 7 chunks that still have no year. Three do not need years (a table of contents and two tables of ages). In three, each year stands alone on its own line, so our rule of two years on one line does not find it (American Express page 155, PepsiCo pages 41 and 48). In one, the table starts on the page before (Amcor pages 27 and 28), which is close to the student's guess about tables that continue further.
- Problem found: the fix can copy the wrong line. On Amcor page 101, the right row is "2023 2022 2021", but the table row "Less: 2018/2019 Restructuring programs" also has two years, so it replaced the right one. A stricter rule, where the years must be in separate columns, copies the right row on this page. The student will look at this page next (part 4c-3).
- The student looked at Amcor page 101 and saw that the copied line is a row of values, not the row of column names. Part 4c-3 is done: the first version of the fix can copy the wrong line.
- The student suggested two ways to recognise the right row: years separated by white space, or the words "$ in millions", and said the second one must be checked on other tables. Claude checked: of 357 rows with years in separate columns, only 100 also have the word "million" on the same line (Amcor 49 of 73, American Express 44 of 66, AMD 3 of 46, Boeing 3 of 103, PepsiCo 1 of 69). So the words do not work for all reports, but the white space does.
- Claude tested the white space rule (years in at least two separate columns) on all the reports: 3,038 chunks, 403 table chunks, 9 with no year, no chunk over 400 tokens, no missing lines. It has 2 more chunks with no year than the first version, because sentences with years are no longer copied. Of the 132 lines it copies into table chunks, Claude read the 17 unusual ones, and about 4 look wrong (for example a sentence with wide gaps on Boeing page 37). The other 115 were not read one by one.
- The student added `is_year_row` to the notebook. It gives the expected answer on all four example lines. Part 4c-4 is done.
- The student asked what the "Canada" example line is, because it could not be judged without its table. Claude checked: it is on PepsiCo page 86, in a table of tax years still open to audit, where the years are the values and not the column names. The student noted that this means there is more than one table format.
- The rule wrongly accepts four rows of that table (United States, Mexico and two for Canada). A search for rows with year ranges in separate columns found this kind of table on that page only. The Canada line is copied into the next chunk, but that chunk also has the right row of years for its own table, so the harm looks small. Left as a known limit.
- The student put the stricter rule into the cutting function and ran everything again: 3,038 chunks, 403 table chunks, 9 with no year. On Amcor page 101, the second chunk now starts with "2023 2022 2021". Part 4c-5 is done.
- The number of table chunks with no year went from 7 to 9. The student was not sure whether that is worse, so Claude compared the chunks of both versions. On PepsiCo page 82, the first version copied a sentence about 2020 above values that belong to 2021 and 2022, which could mislead the AI model, so no line is better there. On American Express page 154, the first version copied "December 31, 2022, 2021 and 2020:", which was a little useful but did not say which numbers belong to which year.
- The student repeated the two safety checks on the new chunks: the longest has 400 tokens and no lines are missing. The student explained that a chunk without a year is safer than one with a wrong year. Part 4c is done.
- Started part 4d: moving the fix into `learning/splitter.py`. Claude first tried it on a copy outside the project: all 13 tests still pass, and all five reports give 3,038 chunks, the same as in the notebook. Claude also prepared a new test. It passes with the fix, and fails with the old code, with the first version of the rule, and with a version that copies the first row of years instead of the latest.
- After this change, running `05_tables_in_chunks.ipynb` again will give different "before" numbers, because the notebook uses `split_by_size` from `splitter.py`. The student will add a note about this to the notebook.
- The student added the note to the notebook and the fix to `learning/splitter.py`. All 13 tests pass, and Claude checked that the code is the same as the tested copy. Parts 4d-1 and 4d-2 are done.
- The student was not sure whether 13 passing tests prove that the fix works. They do not: the same 13 tests passed before the fix, and none of their example texts has a row of years. The next step is a test made for the fix (4d-3).
- The student added the test `test_split_by_size_copies_the_latest_years` and saw it pass, fail with the old rule, and pass again after putting the new rule back. The student named the line that the old rule copied: "Less: 2018/2019 program". All 14 tests pass. Part 4d is done.
- Reviewed part 4 on the five reports with the real `splitter.py`: 3,038 chunks, the longest has 400 tokens, and all 1,229 pages with text are covered. Table chunks with no year went from 47 to 9. On the 29 pages that hold evidence for the test questions, they went from 9 to 1 (American Express page 155).
- The review also found a new weakness: when a page has a second table without its own row of years, the next chunk can get the years of the earlier table. Claude read the 8 chunks that looked suspicious. Three of them are right (Boeing page 96 and two on PepsiCo page 94), and five have the years of an earlier table (AMD 82, American Express 121, Boeing 31, PepsiCo 71 and 79). With the 4 found before, that makes at least 9 wrong lines of 132. Not all of the 132 were read. Part 4 of Step 2 is done, with these known limits.
- The student agreed with the plan for part 5 (two tests and a look back at Step 2). Committed part 4: the fix, its test, the notebook, the plan and this log.
- Uploaded part 4 to GitHub. Started part 5. Claude prepared the two missing tests and tried them outside the project: both pass with the real `splitter.py`, and each one fails when the code it protects is taken out.
- The student added `test_split_by_size_never_mixes_reports` and saw it pass, fail when the shared lines are not emptied for a new report, and pass again. Part 5a is done.
- The student added `test_split_by_size_shares_lines_between_pages` and saw it pass, then fail when no lines are shared.
- Problem: after the change was undone, `splitter.py` still had an extra pair of square brackets, `shared = [get_useful_lines(...)[-shared_lines:]]`. This puts a list inside a list, so the code stops with an error on the second page. Claude found it when running all the tests before the review of Step 2: 15 passed and the new test failed. So the new test caught a real mistake on its first day. The student still has to fix it.
- The student fixed the extra brackets. `splitter.py` is the same as the version on GitHub again, and all 16 tests pass. Part 5b is done.
- Looked back at Step 2 on the five reports. There are two ways of splitting to compare: whole pages (1,229 chunks) and smaller chunks (3,038). With whole pages, the search model would not read about 24% of the text, because 691 pages are over its limit. With smaller chunks it reads everything: the longest has 400 tokens and no lines are missing.
- Also checked: no chunk has a line from another report, and 1,222 of the 1,224 pages that follow another page share its last lines. The other two (Boeing 59 and 61) come after pages without words, so there is nothing to share. All 35 pieces of evidence for the test questions are on pages that have chunks. Step 2 is done.
- Not proven yet: that smaller chunks help the search find the right page. Step 3 will measure it.
- Committed the last two tests of Step 2, the plan and this log, and uploaded them to GitHub.
- Prepared the plan for Step 3, part 1 (search by matching words). To see what to expect, Claude made a rough version outside the project and tried it on the 30 test questions. The right page was among the first 5 pages found for only 3 to 9 of the 30 questions, depending on the version. Many questions use words that are not on the right page: for example, "quick ratio" is not on AMD page 56, the balance sheet needed to work it out.
- Claude suggested measuring right after the first search is built, instead of waiting for part 3 of the plan, so that every later idea has a score to beat. Waiting for the student's agreement.
- The student created `06_word_search.ipynb` to start part 1 of Step 3. Changed the plan so that part 1 also measures the first search.
- The student explained why matching words does not find AMD page 56: the words of the question are not on the page, only very common ones. Claude checked: of the 28 different words in that question, only "and" and "to" are on the page.
- The student asked when embeddings come in, and said that bad embeddings make the search bad. Claude made a rough test outside the project with the search model we chose (`bge-small-en-v1.5`). The right page was among the first 5 pages for 9 of the 30 questions with smaller chunks, and 8 or 9 with whole pages. The best rough word search also found 9. So search by meaning is not clearly better by itself in this rough test, and both need to be measured properly. With only 30 questions, a difference of one or two means little.
- Turning all 3,038 chunks into embeddings took about 32 seconds on the laptop's graphics card.

### 2026-12-28

**Done**
- The student loaded the 30 test questions in `06_word_search.ipynb` and read them. Part 1a of Step 3 is done.
- The student made two predictions before any search was built. Easy: "What industry does AMCOR primarily operate in?" (Amcor page 5), because it is short and has few, specific words. Hard: the question about American Express's operating margin (page 96), because it needs a certain year and has "if" and "explain" parts.
- Claude compared the words of both questions with their right pages. The Amcor question shares 3 of its 7 words with the page ("amcor", "in", "industry"). The American Express question shares only 5 of 27, all common ones ("2022", "a", "and", "for", "of"), and "operating margin" is not on the page. Whether the search finds these pages will be checked in part 1c.
- The student compared the words of the two questions with their pages in the notebook and got the same results as Claude (3 of 7 and 5 of 27). The student explained that sharing more words does not help if they are only common words, and picked "industry" as the most helpful one. Claude counted on how many of the 1,229 pages with text each word appears: "amcor" 66, "industry" 89, "2022" 526, "a" 1,058, "for" 1,066, "in" 1,135, "and" 1,174, "of" 1,213. Part 1b-1 is done.
- Problem: cell 6 of `06_word_search.ipynb` gave `ModuleNotFoundError: No module named 'transformers'`. The cause: the notebook was running with the laptop's main Python 3.11, not the project's `.venv`. Both are version 3.11.9, so they look alike. The first 5 cells worked because they only use tools that come with Python. The fix is to choose the `.venv (3.11.9)` kernel and run all the cells again.
- The student switched the notebook to the `.venv` kernel and the error was gone.
- The student built the simplest search and tried it on the question predicted to be easy. The right page, Amcor page 5, is not among the 5 results, and 4 of the 5 are from other companies. The student explained that the search only matches words, whatever they are. Claude compared the words: the right page shares "amcor", "industry" and "in", while American Express page 152 wins with "industry", "in", "operate" and "primarily", without the word "amcor". Part 1b is done.
- Claude ran the measuring code before giving it to the student: the simplest search finds the right page for 4 of the 30 questions with smaller chunks, and 3 of 30 with whole pages. Only 51 of the 150 results come from the right company.
- The student measured the simplest search in the notebook: the right page is among the best 5 results for 4 of the 30 questions. This is the first score to beat.
- The student said the questions that were found have more specific words. Claude checked: they share on average 2.25 rare words (on fewer than 100 pages) with their right page, and the missed questions 0.73. This fits the student's idea, but only 4 questions were found, so it is weak evidence. 14 of the 26 missed questions share no rare word at all with their right page, so counting rare words more cannot be expected to help those.
- The student's prediction for the hard question was right: 2,446 of the 3,038 chunks share more words with it than the right page does. The prediction for the easy question was wrong.
- The student compared the two ways of splitting with the simplest search: 4 of 30 for smaller chunks and 3 of 30 for whole pages. Both found the same 3 questions, and smaller chunks found one more (PepsiCo's geographies). One question is too small a difference to choose a way of splitting. Part 1c is done.
- The student was not sure what a difference of 4 and 3 means. Explained that a difference of one question can be luck.
- Before starting part 1d, Claude tried giving rare words more points, outside the project. It does not clearly help: 3 of 30 with smaller chunks and 4 of 30 with whole pages. The well-known method BM25 gives 3 and 5. One likely reason is that some question words, such as "what", are rare in annual reports (39 chunks) but say nothing about the topic. The student will look at this next.
- The student counted how many chunks have each word: what 39, operate 96, amcor 132, industry 148, does 244, primarily 424, in 2,775. Part 1d-1 is done.
- Claude looked at the words of all 30 questions. Some are in no chunk at all, so they can never match: "FY2022", "FY2023", "FY21", "drove", "quick" and "Boeing's". The reports write "2022" and "Boeing". This may be worth fixing later.
- Claude tried the next step before giving it to the student: with more points for rare words, 3 of the 30 questions are found with smaller chunks (before: 4).
- The student tested giving rare words more points: 3 of the 30 questions are found (before: 4). Part 1d-2 is done. The idea did not help by itself, but a difference of one question can be luck.
- The student saw that "what" gets the most points without being useful, and doubted that "operate" is really rare in financial reports. Claude checked: "operate" is in 96 chunks, but 906 of the 3,038 chunks have some form of it ("operating", "operations", "operates" and so on). Matching exact words treats these as different words.
- Claude tested the next idea, ignoring question words and other very common words. With every word counting the same, 6 of 30 questions are found (before: 4), and Amcor page 5 is one of them. With rare words counting more, it stays at 3.
- The student removed the empty words from the questions and measured again: 6 of 30 when every word counts the same, 3 of 30 when rare words count more. The student would keep the version with 6. Part 1d-3 is done.
- Claude ran the same two searches on whole pages, and the order is the other way round: 5 when every word counts the same, 6 when rare words count more. So these small differences are not a reason to choose one yet.
- Across all 8 combinations tried so far (two searches, with and without empty words, two ways of splitting), only 8 different questions are ever found, and 22 are never found. BM25, a well-known word search, finds 4 (smaller chunks) and 5 (whole pages) with the empty words removed.
- The student ran the two searches on whole pages: 5 and 6 of 30, the same as in Claude's test. Part 1d is done.
- For the question "Was American Express able to retain card members during 2022?" the student guessed that the report uses "keep", "retention" or "loyalty". "Retention" is right: the page says "Card Member retention remained high", which is the sentence that proves the answer.
- Correction: Claude had used this question as an example of words that are not on the page. That was wrong, because "retain" is on the page too. The search misses it because 17 other chunks share more words with the question.
- Claude compared the words of the 22 questions that no version finds with their right pages, without the empty words. 14 of them share no rare word (on fewer than 100 pages) with the page. The other 8 share at least one, but other chunks score higher.
- Reviewed part 1: there is a score for each version on both kinds of chunks (3 to 6 of 30), and we can explain most misses. Part 1 of Step 3 is done. No version is clearly the best, so nothing moves to a `.py` file yet.
- The student agreed with the plan for part 2 (search by meaning). Committed part 1 (the word search notebook, the plan and this log).
- Uploaded part 1 to GitHub and started part 2a. Claude tried the first cells before giving them to the student. The search model turns each text into 384 numbers. Similarity to "operate": "operating" 0.90, "operations" 0.88, "run" 0.72, "business" 0.66, "banana" 0.57. So unrelated words do not get 0, and only the order is useful.
- Found a weakness to show the student: "Profits went up" is closer to "Profits went down" (0.85) than to "Net income increased" (0.83).
- The student ran the comparisons in `07_meaning_search.ipynb` and got the same numbers as Claude. The student guessed that "Profits went up" would be closer to "Net income increased", and got the opposite (0.83 and 0.85). The student suspected the shared word "profits". Claude tested this: with "Costs went down" instead of "Profits went down", the similarity falls from 0.85 to 0.72, so the shared word does matter. Part 2a is done.
- The model does notice direction a little: "Net income increased" gets 0.83 and "Net income decreased" 0.66. Years are harder: for a question about Boeing's net income in 2022, a text about 2022 gets 0.97 and one about 2021 still gets 0.90. The search could bring back the wrong year.
- Claude tried the next cells: turning the 3,038 chunks into embeddings took 34 seconds, the saved file is 4.7 MB, and it loads back exactly the same. It goes in `data/`, which is not uploaded to GitHub.
- The student turned all 3,038 chunks into embeddings and saved them in `data/chunk_embeddings.npy`. The file loads back the same. Part 2b is done.
- The student explained that saved embeddings belong to the chunks they were made from, so they no longer match if the chunks change.
- Claude tried the search by meaning before giving it to the student. For "What industry does AMCOR primarily operate in?" all 5 results are from Amcor, and the right page (5) is the fifth. The model's makers suggest adding a fixed sentence in front of each question; in a rough test on the 30 questions this made no clear difference (9 with it, 10 without), so it is left out.

### 2026-12-29

**Done**
- Problem: `search_by_meaning` in the student's notebook gave only 1 result for each question instead of 5, always Amcor page 1. The cause was indentation: the lines that sort and return the results were inside the `for` loop, so the function stopped after the first chunk. The student will move them out of the loop.
- Claude compared the results of its own run with the pages. For the Amcor question, the first result (page 55) also says "Amcor is a global leader in", so it holds the answer too, although only page 5 counts as right in FinanceBench. For the American Express question, the right page (45) is not in the first 5. One of the results (page 9) is about keeping colleagues, not card members.
- The student fixed the indentation and now gets 5 results for each question, the same as Claude. Part 2c is done.
- The student noticed that wrong pages score higher than the right one, and asked if a different embedding technique would help. Claude tried two ideas quickly outside the project. A reranker (a second model that reads the question and a chunk together) puts Amcor page 5 first for that question. But over all 30 questions neither idea helps yet: search by meaning alone finds 10, with the reranker 9 (choosing from 20 chunks) or 7 (from 50), and combined with word search 7. These are rough tests. A different embedding model was not tried.
- Added a different embedding model and a reranker to part 4 of Step 3 in the plan.
- Search by meaning is much better at finding the right company: 136 of 150 results, compared with 51 of 150 for the simplest word search. The name in the question matters: with "the company" instead of "AMCOR", the results come from four different companies.
- One search takes about 0.04 seconds, comparing the question with all 3,038 chunks one by one.
- The student measured one search: 0.042 seconds. So speed is not a reason for a vector database, but the student wants to use one to learn it (see D30).
- The student explained embeddings as numbers made so that sentences with similar meanings are near each other.
- Claude tried Chroma outside the project. Storing the 3,038 chunks took about 4 seconds and 69 MB. For one of the 30 questions its results are a little different from our own exact search. The likely reason is that Chroma uses a faster method that is not always exact.
- The student stored the 3,038 chunks in Chroma. Part 2e-1 is done.
- The student explained that the stored report name lets the search look only at one company's chunks.
- Claude tried the next cells before giving them to the student. For the question "What was the net income in 2022?", the results come from three companies. When the search is limited to Boeing, all 5 are from Boeing. Limiting is an option for part 5 of Step 3, where we test whether the user should choose a company.
- Problem: cell 14 of `07_meaning_search.ipynb` gave `AttributeError: 'dict' object has no attribute 'append'`. In cell 13, `result = {` was typed as `results = {`, so the list was replaced by a dictionary. The student asked Claude to correct it. Claude changed only that word and tested the three cells: they work.
- After running the corrected cell again, the student got the expected results: Chroma gives the same 5 results as our own search for the Amcor question, and with the filter all results are from Boeing. Part 2e is done.
- The student explained why the search finds Boeing page 27 ("net loss") for a question about "net income": both are about the same topic. The model gives them a similarity of 0.79, and "net income" and "banana" 0.53.
- Reviewed part 2: the student can type a question, get the 5 closest chunks from our own search or from Chroma, and limit it to one report. Part 2 of Step 3 is done. The real score on the 30 questions comes in part 3.
- Claude showed the smaller steps of part 3. Waiting for the student's agreement.
- The student asked whether there are different embedding techniques and whether to try them after part 3. Yes: this is in part 4 of Step 3, once part 3 has given a score to beat.
- Committed part 2 (the search by meaning notebook, the plan and this log) and started part 3.
- The student measured search by meaning (Chroma, smaller chunks): the right page is in the best 5 for 10 of the 30 questions. The best word search with smaller chunks finds 6.
- Claude compared the two lists. Both find 3 of the same questions, word search alone finds 3 more, and search by meaning alone finds 7 more. Together they find 13. The best 10 results of search by meaning alone find 11. Search by meaning looks better, but a difference of 7 to 3 can still be luck (about 1 chance in 6).
- Right pages found by search by meaning: Boeing 5 of 7, Amcor 2 of 4, AMD 2 of 7, American Express 1 of 7, PepsiCo 0 of 5.
- Claude tested leaving out the pages after the signatures (exhibits such as contracts and pension rules), which are 1,241 of the 3,038 chunks. The score stays at 10 and 6, so this idea is dropped for now.
- Part 3 of Step 3 is done. Looked up other free embedding models for part 4: bigger general models (such as `bge-base-en-v1.5` and Qwen3-Embedding-0.6B) and community models trained on financial text. One finance model, `BGE-Finetuned-FinBench`, may have been trained on questions like our test questions. That would make its score unfair, so its training data must be checked before using it.
- Claude showed the plan for part 4 and is waiting for the student's agreement.
- The student agreed with the plan for part 4. Started part 4a (other embedding models).
- Checked the training data of the finance models before downloading anything. F: has 44 GB free.
- Decided which embedding models to test (see D31).
- The measuring code is needed in every experiment of part 4, so it moves from the notebooks into `learning/measure.py` with its own tests. Claude tried it outside the project: 3 tests pass, and they fail when the page numbers are counted from 0 or the report is not checked.
- The student asked for a faster way: the whole experiment in one notebook instead of one cell at a time. At the student's request, Claude created `08_embedding_models.ipynb`, which tests all three models with the same chunks and questions. The student is running it.
- Checked the code before running it on the new models. With `bge-small` it finds the same 10 questions as `07_meaning_search`. Found one problem: FinModernBERT counts the many spaces in our tables as tokens, so 357 of the 3,038 chunks were too long for it (limit 512). With the extra spaces removed, only 1 chunk is slightly too long. The notebook removes them for all models.
- `learning/measure.py` has not been created yet. The notebook has its own copy of the two checking functions.
- The student asked if there are other suitable models. Claude checked the sizes and licences of 11 free models. Good options for this laptop: `ibm-granite/granite-embedding-small-english-r2` (95 MB), `Alibaba-NLP/gte-modernbert-base` (298 MB) and `Qwen/Qwen3-Embedding-0.6B` (1.2 GB). Suggested adding the first two to the test. Left out: models that need their makers' own code or an approval, or that may not be used commercially.
- First results of `08_embedding_models.ipynb`, run by the student: `bge-small-en-v1.5` finds 10 of 30 and `bge-base-en-v1.5` (about 3 times bigger file, 768 numbers instead of 384) also finds 10 of 30. A bigger model from the same family did not help on our questions. The finance model is still downloading.
- The student switched off the finance model in the notebook. At the student's request, Claude changed `08_embedding_models.ipynb` to test Granite instead (see D32): the Granite cell, the comparison table and three text cells. The results for the first two models were not touched.
- Added a new idea to part 4 of the plan: put the company and year in the text of each chunk. Claude read only the search summary of the study behind it, not the study itself.
- Paused because the laptop has to be turned off. Granite was about two thirds downloaded, so Claude switched to a download that can continue later. The changed notebook cells have not been tested or run yet. Next: finish the download, test the cells on a small sample, then the student runs the notebook.
- After the restart, Claude finished downloading Granite and checked that the file is complete. The new Granite cell and comparison table work on a small sample (60 chunks and 3 questions). This only shows that the code runs. It says nothing about Granite's real score, because finding a page among 60 chunks is much easier than among 3,038.
- The student ran the whole `08_embedding_models.ipynb`. Right page in the best 5: `bge-small` 10, `bge-base` 10, Granite 12 of 30. We keep `bge-small` (see D33). Part 4a is done.
- 7 questions are found by all three models and 15 by none of them. Granite by report: Boeing 5 of 7, Amcor 2 of 4, AMD 2 of 7, American Express 1 of 7, PepsiCo 2 of 5.
- Claude checked whether pages full of numbers explain the misses. They do not: such pages are the right pages for 6 of the 15 missed questions, and for 7 of the 15 that at least one model found.
- The student asked for a web search for good models for financial reports before moving on. Claude used the public MTEB results and a finance benchmark by VAGO Solutions. Both include a FinanceBench test with 150 questions. Scores from 0 to 100 (nDCG@10): EmbeddingGemma-300m 78, EmbeddingGemma-2 76, Snowflake arctic-embed-l-v2.0 76, Qwen3-Embedding-0.6B 75, FinModernBERT 71, Granite R2 (the bigger version) 71, `bge-base` 68, `bge-small` 62, Granite small 62, FinLang investopedia (a finance model made from `bge-base`) 50.
- What this shows: a finance model is not always better for our kind of question. What it does not show: how these models do on our chunks. The VAGO test lists only 145 pieces of text to search, and we have 3,038. In our own test `bge-base` was not better than `bge-small`, although it scores 6 points higher in MTEB.
- Three small projects on GitHub also measure search on FinanceBench. One reports that rewriting the question with an AI model helped most. Another reports that adding the company and year to each chunk does not help when the search is already limited to one report. We have not tested either.
- Claude suggested testing one more model, `Qwen3-Embedding-0.6B`, which D31 kept for later. Waiting for the student's answer.
- Claude downloaded Qwen3-Embedding-0.6B and checked that the file is complete. Added it to `08_embedding_models.ipynb`, with the question instruction from its makers. The new cell works on a small sample (111 chunks and 3 questions). It uses about 1.5 GB of GPU memory, and at the speed of the sample all 3,038 chunks should take about 3.5 minutes. The real score is not known yet: the student runs the notebook.
- Before seeing Qwen's score, the student guessed 15 and Claude guessed 13.
- The student ran the Qwen cell: 13 of 30. We keep `bge-small` (see D35). Part 4a is done.
- All four models find the same 7 questions, and all four miss the same 14. Qwen is the only one that finds the question about PepsiCo's geographies. Qwen by report: Boeing 6 of 7, PepsiCo 3 of 5, AMD 2 of 7, Amcor 1 of 4, American Express 1 of 7.
- The student suggested changing to Qwen because it has the best score. Claude disagreed with deciding it now: the result is below the rule set before the test, and the gap can be luck. Qwen is kept in the test, next to `bge-small`, in part 4b.
- Claude suggested a fairer final check for part 6: test the best methods on new questions from reports we have not used. FinanceBench has 7 other annual reports with 3 questions each (21 questions). Waiting for the student's answer.
- The student asked Claude to create `09_combine_searches.ipynb` and wants to type the new code. Claude filled in only the code copied from notebooks 06 and 08 and left the new cells empty. Claude tested the code for the first step outside the project: it finds 6 with word search and 10 with search by meaning, the same as before.
- The student typed and ran step 1 of `09_combine_searches.ipynb` (all chunks in order for each question). It finds 6 with word search and 10 with search by meaning, the same as in notebooks 06 and 07.
- The student explained why a chunk in 8th place in both searches can be worth keeping: both searches rate it well, not just one. This is the idea behind the shared ranking.
- The student added Qwen to `09_combine_searches.ipynb` and saved its embeddings in `data/qwen_embeddings.npy`. It finds 13, the same as in notebook 08.
- Problem: a test by Claude stopped with "Insufficient system resources" (WinError 1450). The laptop had about 0.6 GB of free RAM, and 3.8 of 4 GB of GPU memory was in use. Two notebooks were loaded, each reserving about 4.8 GB. The likely fix is to restart notebook 08, which is not needed now. Claude tested the code for the fixed places with small made-up lists instead, so its real score is not known yet.
- At the student's request, Claude added the two cells for the fixed places to `09_combine_searches.ipynb`. They have not been run yet.
- The student ran the fixed places in `09_combine_searches.ipynb` (3 results from search by meaning, 2 from word search). Both scores go down: `bge-small` from 10 to 7, Qwen from 13 to 9. Before the run, the student expected both to go up, and Claude guessed 11 and 12.
- Claude checked why. All 9 lost questions had the right page in 4th or 5th place of the search by meaning, which are the places given away. Only 1 question is gained for each model. The first 2 results of word search have the right page for only 2 of the 30 questions, and 39 of those 60 results are from the wrong company.
- Restarting notebook 08 freed the memory: the free reserve went from about 1.6 GB to 5.9 GB, and the test that failed before now runs.
- At the student's request, Claude added the two cells for the shared ranking to `09_combine_searches.ipynb`. The student has not run them yet.
- The student ran the shared ranking: `bge-small` 7 and Qwen 10, both lower than alone (10 and 13). `bge-small` gains 1 question and loses 4, Qwen gains 2 and loses 5. We do not combine the searches (see D37). Part 4b is done.
- Committed and pushed notebooks 07, 08 and 09, the plan and this log at the student's request, then started part 4e (rewrite the question).
- The student created `learning/measure.py` and `tests/test_measure.py`. All 19 tests pass. In Claude's copies, the new tests fail when pages are counted from 0, when the report is ignored, and when more than the best 5 results count. Step 1 of part 4e is done.
- Claude created `10_rewrite_questions.ipynb` with the setup filled in. The student types the new code. Claude tried the code outside the project on two missed questions. For the Amcor "quick ratio" question, Gemini (`gemini-3.5-flash-lite`) suggests words such as "Consolidated Balance Sheets", "Current Assets" and "Inventories". Only the question text is sent to Gemini, not the reports or the right answers.

### 2026-12-30

- The student typed and ran the first cells of `10_rewrite_questions.ipynb`. For the Amcor "quick ratio" question, 7 of the 8 terms Gemini suggests are on the right page. The page says "Short-term debt" where Gemini suggests "Short-term Borrowings".
- The student found that "quick ratio" is not on the right page, and that Gemini lists the numbers needed to work it out.
- The student explained how rewriting can hurt: a simple question can lose its meaning when it is replaced with technical words. Because of this, we test two ways: "replace" (only the new words) and "add" (the old question and the new words). Rule, set before seeing any score: use rewriting only if it finds 15 or more of 30.
- Problem: rewriting stopped after 29 of 30 questions with "Server disconnected without sending a response". The connection to Gemini failed, not our code. Nothing was saved, because the code Claude gave saves the file only at the end. The 29 texts are still in the notebook's memory. Fix: a cell that continues with the missing question and then saves.
- The student ran the extra cell, and all 30 rewritten questions are saved in `data/new_questions.json`. Claude checked them: none is empty, each names the right company, and they have 16 to 31 words. Some words are only guesses by Gemini, such as "Section 3.1" for an Amcor question.
- Claude tested the search code for the rewritten questions outside the project. With the old questions it finds 10 (`bge-small`) and 13 (Qwen), the same as before, so the new code measures in the same way. The student runs it for the scores of the new questions.
- The student ran the search with the rewritten questions: Replace finds 14 (`bge-small`) and 17 (Qwen), Add finds 11 and 17. The old questions still give 10 and 13. See D39. Part 4e is done.
- With Qwen, rewriting finds 6 (Replace) and 4 (Add) of the 14 questions that all four models missed before. The student's worry was right: "What drove operating margin change" is lost with Replace and kept with Add.
- Claude checked how far down the list the right page is, with Qwen. In the best 5, 10 and 20 results: old question 13, 17, 18; Replace 17, 21, 24; Add 17, 21, 23. So a reranker that looks at the best 20 can find at most 24 or 23. A simpler idea for Step 4 is to give Gemini the best 10 or 20 chunks instead of 5. Not tested yet.
- Committed and pushed `measure.py`, its tests, notebook 10, the plan and this log at the student's request, then started part 4c (reranker).
- Claude created `11_reranker.ipynb` with the known code filled in, and tested the first step outside the project. It finds 17 with Replace and 17 with Add, the same as in notebook 10.
- The student ran step 1 of `11_reranker.ipynb` (20, 17, 17) and explained why 20 results still give 17: `count_found` only looks at the best 5.
- The download of the reranker is slow. Meanwhile Claude tested the code with the small reranker we already have (`ms-marco-MiniLM-L6-v2`). With the old question it lowers the score from 17 to 10 (Replace) and 11 (Add), and it loses most questions that rewriting had won. So in the notebook the reranker gets the same text as the search, not only the old question. This was decided before testing the stronger reranker.
- With the same text as the search, the small reranker finds 17 (Replace) and 10 (Add) of 30, so it does not help. The stronger reranker is not tested yet.
- The stronger reranker is downloaded, and the file is complete. Claude tested the code of steps 2 and 3 with it: scoring 1,200 pairs takes about 1 minute and 0.7 GB of GPU memory. The student runs it for the scores.
- The student ran the stronger reranker: 19 (Replace) and 18 (Add) of 30, against 17 without it. We do not use it (see D41). Part 4c is done.
- At the student's request, Claude created the whole notebook `12_ways_of_splitting.ipynb` and tested it on part of the pages, including the longest ones. It uses about 1.3 GB of GPU memory. The student runs it for the scores.
- The student ran `12_ways_of_splitting.ipynb`. One chunk per page finds 19 and 19, whole pages 19 and 19, 800 tokens 19 and 18, against 17 and 17 now. We keep chunks of 400 tokens (see D43). Part 4d is done.
- One chunk per page is a special case: it can never lose a right page. Every page in the old best 5 is also in the new best 5, and the free places go to new pages. In our test it gains 2 questions and loses 0, with the same amount of text. Claude should have seen this before setting the rule. Claude suggested using it anyway and is waiting for the student's decision.
- Its weak point: only one piece of the page is kept. In the questions it finds, that piece holds on average 82% (Replace) and 77% (Add) of the words of the evidence, and the whole page holds all of them. So in Step 4 Gemini could get the whole page of each result.
- Committed and pushed notebooks 11 and 12, the plan and this log at the student's request, then started the review of part 4.
- Review of Step 3 part 4 on real results (Qwen, rewriting, one chunk per page). Claude looked at the 7 questions that nothing in notebook 12 found:
  - 2 of them did find the answer, on a page that FinanceBench does not list: American Express tax rate (page 146) and PepsiCo restructuring costs (pages 64 and 79). The chunks themselves hold the numbers. The score stays 19, because only these 7 questions were checked this way.
  - 5 are real misses: Amcor acquisitions, AMD customer concentration, American Express geographies, Boeing customers and PepsiCo legal battles. Their right pages are at place 33 or lower, or not in the results at all.
- Problem found in the review: a chunk can start with the last 5 lines of the page before, but it only carries the number of its own page. Example: a chunk labelled American Express page 50 holds the tax rate sentence that is printed on page 49. 1,199 of the 3,038 chunks start with lines from the page before. An answer from those lines would show the wrong page. Not fixed yet, added to Step 4 part 3 in the plan.
- Finished the review of Step 3 part 4. The student chose how to fix the page numbers (see D45). Part 4 is done, and Claude showed the plan for part 5.
- Started Step 3 part 5. Claude created `13_choose_company.ipynb` with the known code. The student types the new code.
- Part 5a: the student typed the filter and ran it. Searching only in the right company's report finds 19 (Replace) and 19 (Add), the same as searching all the reports.
- Why nothing changed: only 2 (Replace) and 4 (Add) of the 30 questions had a wrong company in the best 5. Where the right page was already found, it only moved up (question 8, Add: from place 3 to 1). In the other two (questions 14 and 15, Add) the right page is too far down.
- Part 5b: the student took the company names out of the 30 questions and let Gemini rewrite three of them. Gemini made up a company each time: "Apple Inc." twice and "Acme Corp" once. Claude saw the same in its own test (Apple four times out of five).
- Likely cause: our instructions say "Keep the company name and the year", also when the question has no company name. Claude tested one extra line, "If the question does not name a company, do not add a company name." With it, Gemini made up no company in 13 tries (11 different questions).
- Before seeing any score, made the rule of D46 more exact: we compare the better score (Replace or Add) without the filter to the better score with the filter.
- Problem in 5b: the student added the new line to the instructions, but the cell was not run again before all 30 questions were rewritten, so the old instructions were used. 26 of the 30 lines have a made-up or guessed company name (25 Apple, 1 American Express).
- After running the corrected cell, the three test questions had no made-up company. But the loop then loaded the old saved file instead of rewriting again ("Saved: 30" with no lines above it), because Claude's code continues from the file if it exists. The scores from this run (all reports 6 and 5, one report 16 and 13) use the wrong lines, so we do not use them for the decision. Next: save to a new file name and run again.
- The student ran 5b again with a new file. All 30 lines are new and have no company name. Scores without company names: all reports 7 (Replace) and 6 (Add), one report 14 (Replace) and 11 (Add). The filter gains 7 and 5 questions and loses none.
- Why: without names and without the filter, 105 (Replace) and 104 (Add) of the 150 best results come from the wrong company. With names it was 3 and 7.
- The run with made-up company names found 6, 5, 16 and 13. So we have no proof that the made-up names hurt the score. The differences are 1 or 2 questions, which can be luck. We keep the new instruction line, because a made-up name could point to the wrong report if we ever add that company.
- At the student's request, Claude added the test of D48 to `13_choose_company.ipynb` and ran the same code outside the notebook.
- Result of the extra test in 5b: with the company name given to Gemini, one report finds 17 (Replace) and 16 (Add). Without the name it was 14 and 11, and with the name in the question 19 and 19. All 30 rewritten lines have the right company name and no wrong one.
- Seen in this test: a different wording from Gemini can change which questions are found, even when the total changes little.
- Part 5c: at the student's request, Claude added word search with the filter to `13_choose_company.ipynb` and ran the same code outside the notebook. The shared ranking finds 22 (Replace) and 20 (Add), see D50.
- Check of this result with other questions, shared ranking against meaning only: name typed in the question 21 against 19 (Replace) and 19 against 19 (Add), no company name at all 21 against 14 and 20 against 11, questions that are not rewritten 12 against 15. So word search helps only together with rewriting.
- With the shared ranking and Replace, 8 questions are still missed: 1, 10, 12, 17, 19, 21, 26 and 27.
- Committed and pushed notebook 13, the plan and this log at the student's request, then started the review of part 5.
- Review of Step 3 part 5 on real results (company chosen, name given to Gemini, Replace, shared ranking: 22 of 30). Claude looked at the 8 missed questions:
  - 1 did find the answer on a page that FinanceBench does not list: PepsiCo restructuring costs (pages 64 and 79).
  - 7 are real misses: questions 1, 10, 12, 17, 19, 21 and 26. Their right pages are at places 60, 42, 24, 16, 19, 23 and 100.
- 4 of the 30 questions have signature or certification pages in the best 5 (7 of the 150 results). Leaving these pages out keeps the score at 22, so we do not add code for it.
- The best 10 also find 22, and the best 20 find 25. So with this search, sending Gemini 10 pages instead of 5 would not add a right page on these questions.
- The student agreed that Step 3 part 5 is done. Claude showed the plan for part 6.
- Part 6a: Claude created `14_new_questions.ipynb`, downloaded the 7 new reports from the FinanceBench GitHub page into `data/new_pdfs` and read 1,215 pages (3 blank). For every piece of evidence, at least 96% of its words are on the page we expect, so the page numbers match.
- Part 6b: Gemini rewrote the 21 questions, all with the right company name. Problem: making the embeddings was very slow and stopped after about 15 minutes with a graphics card error (CUDA unknown error), and nothing was saved. Likely cause, not proven: the battery was almost empty (6%, charging, when checked). With the charger in, all 4,090 chunks took under 6 minutes. The notebook now saves after each report.
- Part 6c: the same code first gave the known scores on the old questions (17 and 22, 16 and 20). On the new questions it finds 12 and 13 by meaning only, and 11 and 11 with the shared ranking. See D52.
- The student agreed with D52. Committed and pushed notebook 14, the plan and this log at the student's request, then started part 6d.
- Part 6d: the student typed `learning/search.py`. One function name was different from the one the rest of the code will use (`load_chunk` instead of `load_chunks`). With that name corrected in a copy, it finds 17 of the 30 old questions, the same as the notebook.
- Checked why the filters must come before taking the best 5: with the best 5 taken first, it finds 16 instead of 17, and leaves 4.3 results per question on average instead of 5.
- At the student's request, Claude corrected the function name in `learning/search.py` and created `tests/test_search.py` with 4 tests, which use a small fake model. The tests were first tried on four broken versions of the code, and at least one failed each time. All 23 tests of the project pass.
- The final search goes into two small files instead of one: `search.py` finds the pages, and `rewrite.py` lets Gemini rewrite the question. Then the search can be tested without Gemini.
- The student typed `learning/rewrite.py` and `tests/test_rewrite.py`. The new test found a small typing mistake in the prompt (`company:` instead of `Company:`), and Claude corrected it at the student's request. All 24 tests pass.
- Tried both files together on one real question (Boeing's tax rate, typed without the company name). The right page, 55, is at place 4 of the 5 pages found. Part 6d is done.
- Committed and pushed `search.py`, `rewrite.py`, their tests, the plan and this log at the student's request, then started the review of Step 3.
- Review of Step 3 with the final files. `search.py` finds 17 of the 30 old and 12 of the 21 new questions, 29 of 51 together (57%).
- Claude looked at the 9 missed new questions:
  - 4 found the answer on a page that FinanceBench does not list: Best Buy gross margin (page 25), Johnson & Johnson sales growth (page 47), Pfizer's gain in 2019 (pages 50 and 64) and Verizon's debt (page 56: 150,868 to 150,639, which is 229 less).
  - 1 is partly found: 3M page 33 has the -0.9% of the consumer segment, but not the other segments to compare with.
  - 4 are real misses: Best Buy cash flow, CVS Health legal battles, what drove the Johnson & Johnson gross margin, and the companies Pfizer bought.
  - This was only checked for whole pages of these 9 questions, so the score stays 29 of 51.
- Right page by number of pages, all 51 questions: best 5 finds 29 (57%), best 10 finds 34 (67%), best 15 finds 40 (78%), best 20 finds 44 (86%). This is different from the shared ranking in the review of part 5, where the best 10 found no more than the best 5.
- 5 whole pages are about 3,450 tokens on average, and 10 about 6,900. This fits in Gemini's free limit of 250,000 tokens a minute. We do not know yet if more pages give better answers.
- The student agreed that Step 3 is done. Claude showed the plan for Step 4.
- The student agreed with the plan for Step 4 and with D53 and D54. Started part 4a.
- Claude created `15_first_answers.ipynb` with the known code and tested the new code on one question (the largest liability of American Express in 2022). Gemini answered "Customer deposits, $110,239 million, page 98", the same as FinanceBench. The student types the new code.
- Correction: Gemini counts about 11,700 tokens for these 10 whole pages, not about 6,900. The earlier numbers came from our own token counter, which counts differently from Gemini and leaves out the many spaces in tables. It still fits in the free limit of 250,000 tokens a minute.
- At the student's request, Claude finished notebook 15 and ran it. `search` can now return more than 5 pages (`how_many`). Gemini's answer to the first question matches FinanceBench: customer deposits, $110,239 million, page 98. Part 4a is done.
- The student suggested a new notebook to test whether Gemini uses our pages or its memory. Claude created and ran `16_pages_or_memory.ipynb` with three questions, asked once each in four ways:
  - No pages: Gemini gave the exact number for PepsiCo and Boeing, and a wrong number for American Express ($114,357 million instead of $110,239 million).
  - Our real pages: 3 of 3 correct.
  - Our pages with a changed number: 3 of 3 answers use the changed number, so Gemini reads our pages.
  - Our pages without the ones that have the number: for American Express and PepsiCo it says that the number is not there. For Boeing it still answers $66,608 million and says it worked it out from percentages on pages 31 and 40. Those percentages give about $66,326 and $67,735 million, so the number most likely comes from its memory.
- Also seen: Gemini names pages that do not have the number (American Express pages 99 and 170, Boeing page 22). Part 4c checks this.
- Problem: Gemini's servers were too busy a few times (error 503) and the notebook stopped. The notebook now waits and tries again, up to 6 times. `rewrite.py` can have the same problem, so this is added to part 4e.
- Committed and pushed notebooks 15 and 16, the change in `search.py`, the plan and this log at the student's request, then started part 4b.
- Part 4b: Claude created and ran `17_only_our_pages.ipynb` at the student's request, with 6 questions with and without the right pages and 4 questions with no answer in the report. See D55. In 3 of the 10 "not found" cases Gemini wrote a longer text that contains "not found", so the code must look for these words inside the answer.
- Also seen: with the strict prompt Gemini named 23 pages for 6 answers, and 7 of them do not have the number (American Express 41, Boeing 22, 25, 31 and 58, AMD 45 and 46). Part 4c works on this.
- Part 4c: Claude created and ran `18_check_page_numbers.ipynb` at the student's request. In the first run the code read page 0 for every answer, because Gemini writes `Page: [page 98]` and the code only accepted `Page: 98`. Fixed, and run again. See D56.
- The check notices a wrong number, a page we did not send, and all 42 pages we sent that do not have the number. It gives a false warning for AMD each time: Gemini adds "$23.6 billion", which is right but rounded and not on page 54.
- First look at three harder questions, asked once:
  - Amcor quick ratio: Gemini says it improved, which is right, but calculates 0.61 and 0.65 instead of FinanceBench's 0.67 and 0.69. It mixed up the numbers of the two years. The check warns about these numbers.
  - American Express tax rate: "not found". That is true for the pages we sent. The answer is on pages 44, 49, 65 and 146, and we sent page 50 but not page 49. This is the known weak point of D53.
  - Boeing customers: the answer has "40%", which is not on the page it named (3) but on page 114, which we also sent. The check found this mistake.
- Committed and pushed notebooks 17 and 18, the plan and this log at the student's request, then started part 4d.
- Part 4d: the student sent a screenshot of the pie chart (36%, 32%, 18% and 14%). Claude created and ran `19_read_pie_chart.ipynb` at the student's request. Gemini passed the rule. See D57.
- First look at a question about the chart (the share of International Card Services):
  - Page 6 alone, without the chart numbers: "not found". With them: 18%, page 6. Asked once each.
  - The 10 pages our search found, without the chart numbers: it says that the share cannot be worked out from these pages. With them: 18%, page 6, in 3 of 3 rounds.
  - Our search found page 6 at place 4 without the chart numbers, because the words around the chart are about the same topic.
- The last two cells of notebook 19 were added and run after the others. They used the pages and the first reply saved in the notebook, so the embedding model did not have to load again.
- First look at a harder page, asked once: AES page 13 has 6 charts with 19 numbers. Gemini read all 19 right, compared with what Claude reads in the picture. But it left out the titles of the charts, so "2022: $5,013" does not say that it is revenue. For pages with more than one chart the prompt must also ask for the titles.
- 21 of the 257 pages of the AES report have a picture that covers at least 10% of the page. Some are maps, and many are charts. Some of their numbers are also in tables on other pages. Of our 5 first reports, only American Express page 6 needs this.
- The student agreed with the plan for part 4e and with D58.
- Committed and pushed notebook 19, the plan and this log at the student's request, then started `learning/gemini.py`.
- Change from the notebooks: when Gemini is still busy after 6 tries, the code now stops with an error instead of returning the text "Gemini was too busy to answer." With the text, `rewrite.py` would pass that sentence on as the search text. Claude tried the new code in a private copy with a fake Gemini: 0, 2 and 5 failures give the answer, and 6 failures give the error. One real request also worked. The student types the file.
- The student typed `learning/gemini.py`. Claude checked it: no mistakes, it behaves the same as the tested copy (0, 2, 5 and 6 failures), and one real request worked.
- Claude wrote two small tests for it with a fake Gemini, and tried them privately on the student's file (both pass) and on five broken copies (at least one test fails on each). The student types them into `tests/test_gemini.py`.

### 2026-12-31

- The student typed `tests/test_gemini.py`. One line was missing (`return FakeReply()`), so the fake Gemini gave back nothing and one of the two tests failed. Claude added the line at the student's request. All 26 tests of the project pass.
- Claude tried the next change privately: `rewrite.py` uses `ask_gemini` from `gemini.py`, so it also tries again when Gemini is busy. One real request gave a good search text. The student types the change.
- At the student's request, Claude made the change in `rewrite.py` itself instead of the student typing it. It now uses `ask_gemini`, and the code that connects to Gemini is only in `gemini.py`.
- Notebooks 15 to 19 imported `load_gemini` and `model_name` from `rewrite.py`, so they would have stopped with an error. Claude changed that import line in each. Their saved results did not change. The import lines work, but the notebooks were not run again in full.
- All 26 tests pass, and one real question about Boeing's customers was rewritten correctly. `gemini.py` is finished.
- Committed and pushed `gemini.py`, the change in `rewrite.py`, the tests, notebooks 15 to 19, the plan and this log at the student's request, then started `learning/report_pages.py`.
- Claude created `data/chart_numbers.json` from Gemini's first reply saved in notebook 19, with a title that Claude wrote from the chart. Like everything in `data/`, it is not on GitHub.
- Claude tried `report_pages.py` in a private copy on the real pages: only American Express page 6 gets extra text, `data/pages.json` does not change, and the 10 pages stay in the order of the search. The student types the file.
- The student typed `learning/report_pages.py`. Claude checked it: no mistakes, and it gives the same results on the real pages as the tested copy.
- Claude wrote three small tests for it and tried them privately: all pass on the student's file, and at least one fails on each of eight broken copies. The student types them into `tests/test_report_pages.py`.
- At the student's request, Claude created `tests/test_report_pages.py` instead of the student typing it. All 29 tests of the project pass. `report_pages.py` is finished.
- Claude tried the next file, `check_reply.py`, in a private copy. On 20 answers saved in notebook 18 it gives the same result as the notebook. For the pie chart answer (18%, page 6) it says "OK" with the chart numbers, and "CHECK" without them.
- The student typed `learning/check_reply.py`. Claude checked it: no mistakes, the same code as the tested copy.
- Claude wrote six small tests for it and tried them privately: all pass on the student's file, and at least one fails on each of eight broken copies. One of these copies has the mistake from part 4c, where the code could not read `Page: [page 98]`. They go into `tests/test_check_reply.py`.
- At the student's request, Claude created `tests/test_check_reply.py`. All 35 tests of the project pass. `check_reply.py` is finished.
- Claude tried `answer.py` in a private copy with the real Gemini, using pages saved in the notebooks. The pie chart question gives 18%, page 6, "OK". The American Express tax rate question, where no sent page has the answer, gives "not found". The prompt is exactly the same as in notebook 18. The student types the file.
- At the student's request, Claude created `learning/answer.py`, and also its tests in `tests/test_answer.py` (three tests with a fake Gemini). They were first tried on eight broken copies, and at least one test failed on each. All 38 tests of the project pass.
- The finished file gave the same results with the real Gemini as the private copy: 18 percent, page 6, "OK" for the pie chart question, and "not found" for the tax rate question. Part 4e is done.
- Without the step that looks for "not found", our check would say "WRONG: we did not send this page" for an honest "not found".
- Not tested yet: all the files together, from the question to the answer. Claude suggested this for part 4f.
- The student agreed with the plan for part 4f. Committed and pushed `answer.py`, `check_reply.py`, `report_pages.py`, their tests, the plan and this log at the student's request.
- Part 4f: Claude created and ran `20_review_answers.ipynb` at the student's request, with every third of the 30 FinanceBench questions and 2 questions with no answer in the reports, asked once each. It uses the finished files for the whole way.
- Result, from Claude reading the answers: 4 right (2, 6, 8, 9), 2 partly right (3, 7), 3 wrong or not found (1, 4, 5) and 1 not clear (10). Both questions with no answer got "not found". 12 questions are too few for a score.
- Which step failed: Gemini in 3 (questions 1, 3 and 7), the search in 2 (questions 4 and 5). The student and Claude both expected more search errors. With so few questions this does not show which step is really weaker.
- For 4 of the 10 questions the FinanceBench page was not in the 10 pages sent, but 2 of them were still answered correctly from another page (American Express page 146, Boeing page 114).
- Two FinanceBench answers do not match the report well:
  - Boeing tax rate: the report's own table on page 24 says (0.6)% for 2022 and 14.8% for 2021, as our app does. FinanceBench has 0.62% and -14.76%.
  - PepsiCo restructuring costs: the income statement on page 62 has no such line, and the question says to answer 0 then. FinanceBench says $411 million, which is on pages 64 and 78.
- Problem found: our check says "OK" for questions 1 and 5, and both are wrong. The answers have no numbers, so nothing was checked. Claude suggested that the check says "NO NUMBERS: read the page yourself" in this case. In a private copy this changes only these two results, and the old tests still pass. Not decided yet.
- Our check also warned about "20" in question 7, but that number is from the question. This is added to the ideas for Step 5.
- At the student's request, Claude added the fix of D60 to `check_reply.py`, with a test that failed before the fix and passes now. All 39 tests pass. Committed and pushed it with notebook 20, the plan and this log.
- The student agreed that Step 4 is done, and with the plan for Step 5 part 1: write marking rules, then test if a second AI model can mark the answers.
- Claude read all 51 questions with their FinanceBench answers and wrote a first version of the marking rules. Shown to the student, not agreed yet.
- While writing the rules, Claude changed its mind about question 5 of notebook 20 (American Express geographies), from wrong to partly right: the countries in our answer belong to the regions of the right answer. The table in the notebook still shows the first verdict.
- Another FinanceBench problem: it answers the same question about restructuring costs with 0 for AES and with $411 million for PepsiCo. PepsiCo's income statement has no such line. The one of AES was not checked.
- The student agreed with the marking rules (D61). The student marked three examples with them: two marks were the same as the rules give, and one was stricter.
- Step 5 part 1b: Claude created and ran `21_test_the_judge.ipynb` at the student's request. The judge is `gpt-oss-120b` on Groq. The rule, set before: the same mark for at least 20 of 23 answers, and right and wrong never mixed up.
- First round: exactly 20 of 23, and nothing mixed up, so it passed. It agreed on all 14 made-up answers, but only on 6 of the 9 real answers. One difference was a clear mistake: it read (0.6)% as plus 0.6%.
- Claude added the rule that brackets mean minus. It worked on 3 new answers and on the Boeing tax rate. But three other marks also changed, one of them from wrong to right, and it agreed on only 5 of the 9 real answers. The cause is not known: the new rule or chance.
- Conclusion: the judge should not mark alone. Claude suggested that Claude marks the answers without seeing which test they come from, and the student checks some of them. Not decided yet.
- Groq's free limit is 100 requests a day for each model (checked again today), so 153 marks would need two days.
- The student agreed with D62. Step 5 part 1 is done.
- Committed and pushed notebook 21, the plan and this log at the student's request. The student agreed with the plan for Step 5 part 2 and guesses that 10 pages is a good balance.
- Claude created `22_first_score.ipynb` and started it. It does not print the answers, so that Claude can mark them blind.
- Steps 2a to 2c are done: 57 questions rewritten once, and 171 answers saved (5, 10 and 20 pages for each). The FinanceBench page is in the best 5 for 31, in the best 10 for 35 and in the best 20 for 45 of the 51 questions. With the search texts of the review of Step 3 it was 29, 34 and 44.
- The answers were mixed, and 10 were picked at random for the student to mark (different questions, without "not found"). Claude saved its own marks for these 10 before the student marked them, and did not look at how many pages they come from.
- The student marked 9 of the 10 answers and left one open (the American Express geographies). 8 of the 9 marks are the same as Claude's. The difference is CVS Health: the student says partly right, Claude says right.
- Claude marked all 171 answers and saved the marks before looking at how many pages each answer had. For this it used one more rule: for a yes/no question the reason may be different from the one of FinanceBench, as long as it is true. The student has not agreed to this rule yet. It decided the marks of the CVS Health question, and all three CVS answers got the same mark, so it does not change the comparison there.
- First score, right answers of 51 (partly right, wrong, not found):
  - With our corrections: 5 pages 27 (10, 7, 7), 10 pages 28 (11, 8, 4), 20 pages 37 (6, 6, 2).
  - With the original FinanceBench answers: 5 pages 28 (9, 7, 7), 10 pages 27 (10, 10, 4), 20 pages 35 (7, 7, 2).
- From 10 to 20 pages, 10 questions became right and 1 stopped being right (with our corrections). By chance alone this would happen in about 1 of 100 cases. From 5 to 10 pages, 5 became right and 4 stopped being right.
- 20 pages passes the first two parts of the rule D63, but not the third. For "How much does one can of Pepsi cost in a shop?" Gemini copied a line of our prompt instead of writing "not found". Not decided yet: Claude suggested fixing the prompt and repeating this part before choosing.
- The student's guess was 10 pages.
- Questions wrong with 5, 10 and 20 pages: Amcor quick ratio, Boeing gross margin and AES inventory (Gemini says the measure is not useful or calculates wrongly), and 3M (capital-intensive).
- Our own check is not a good sign of a right answer: of the 43 answers with a "CHECK" warning, 30 are right, and of the 65 answers with numbers and "OK", 7 are wrong. Many of the warnings come from calculated numbers.
- The student agreed with D64 and D65. Committed and pushed notebook 22, the plan and this log at the student's request.
- Claude created and ran `23_repeat_the_score.ipynb` (D65). It stopped after 73 of 142 answers with error 429: 20 long pages went over the free limit of 250,000 tokens a minute. The notebook now waits a minute and tries again, and it carried on from the saved answers. `gemini.py` has the same weakness, because it only tries again when Gemini is busy.
- The question about a can of Pepsi got "not found" 5 of 5 times with the old and with the new prompt. So copying the prompt line is rare, and there is no proof that the new prompt is better.
- Marked blind by Claude, right answers of 51 (partly right, wrong, not found):
  - With our corrections: 10 pages 32 (10, 5, 4), 20 pages 36 (7, 5, 3).
  - With the original FinanceBench answers: 10 pages 30 (10, 7, 4), 20 pages 34 (8, 6, 3).
- The 20 questions with no answer: 19 of 20 "not found" with 10 pages and with 20 pages. Both fail at "What was the net income in 2010?" (American Express) and give $3,135 million, which is the net income of 2020.
- This is not caused by the new prompt. Asked 5 times with 10 pages, the old prompt is wrong 4 times, the new one 3 times, and the new one with an extra rule about years 5 times.
- So 20 pages passes the first two parts of D63 but not the third, and 10 pages does not pass the third part either. Claude suggested choosing 20 pages, and saying openly that this changes the third part of the rule after seeing the result. Not decided yet.
- At the student's request, Claude made the changes of D66 and D67, with three new tests. The two tests for the new behaviour failed with the old code. All 42 tests pass, and one real question got the right answer. `search` still returns 5 pages unless we ask for more, so the app must ask for 20.
- Committed and pushed them with notebook 23, the plan and this log. Step 5 part 2 is done.
- Step 5 part 3: Claude created and ran `24_error_analysis.ipynb` at the student's request, without new Gemini requests. It looks at the 15 answers of the repeat with 20 pages that are not right.
- Causes, from Claude reading the answers next to the reports: Gemini left something out (5, all partly right), Gemini says the measure is not useful (4, all wrong), the search did not find a right page (4: three "not found" and one partly right), a wrong calculation (1) and a wrong conclusion (1). So Gemini caused 11 and the search 4.
- The student saw that four of the five wrong answers have the same cause ("it is not relevant").
- Of the 11 questions that offer "not useful" as a way out and where this is not the right answer, 5 can be answered with numbers or text printed in the report, and Gemini answers these. The other 6 need a calculation, and 5 of them go wrong. Claude's guess, not tested yet: Gemini takes the way out when it would have to calculate.
- The student agreed with the plan for Step 5 part 4: test one new prompt rule for questions that need a calculation, on the 13 questions that offer "not useful" as a way out, 3 times with the old and 3 times with the new prompt. The rule, set before: (1) "not useful" as a wrong answer at most half as often, (2) the two American Express questions stay right, (3) then all 51 questions again, and the score must not go down. Committed and pushed notebook 24, the plan and this log.
- Claude created `25_calculation_prompt.ipynb` and ran round 1 of 3 (26 answers saved). About 470 of the 500 free Gemini requests of the day are used, by our own count. The limit resets at midnight Pacific time, which is 13:30 here. Rounds 2 and 3 (52 requests) run after that. Nothing is marked before all three rounds are done.

### 2027-01-01
- Ran rounds 2 and 3 of `25_calculation_prompt.ipynb`. Claude marked all 78 answers blind and saved the marks before using the key. Right answers of 39 (partly right, wrong, not found): old prompt 22 (6, 11, 0), new prompt 19 (11, 8, 1).
- "Not useful" as a wrong answer: 10 times with the old prompt and 4 times with the new one. The American Express questions stayed right (6 of 6 with both). So parts 1 and 2 of the rule pass. Part 1 passes narrowly: two AES answers say "not meaningful" but give the right number, and Claude marked them partly right. Counted as "not useful" it would be 6, and part 1 would fail.
- Gemini often calculates wrongly with the numbers it names itself: 7 of 12 calculations with the new prompt and 2 of 6 with the old one.
- Part 3: all 51 questions with the new prompt and 20 pages. Claude mixed them with the old prompt's answers from notebook 23 and marked all 102 blind. With our corrections: new prompt 36 right (7 partly, 5 wrong, 3 not found), old prompt 38 (5, 5, 3). With the original FinanceBench answers: 35 with both.
- In notebook 23 Claude gave the same old answers 36 right, and now 38. So a difference of 2 is within Claude's own marking error. The new prompt is not shown to be better, and Claude suggests not using it alone.
- The student asked if Gemini could use a calculator made with Python (D68).
- Claude created and ran `26_calculator_tool.ipynb`. The calculator stops dangerous formulas, and our model can use it. All 39 answers used it. It took 102 requests instead of 39.
- Result: 22 of 39 right (9 partly, 8 wrong), no arithmetic mistakes, American Express 4 of 6. So part 1 of the rule passes and parts 2 and 3 fail. The calculator is not kept with this prompt. These marks are less blind, because all answers came from the same prompt.
- The mistakes that are left: another formula than FinanceBench (Johnson & Johnson 3, AES 1, Amcor 3), a wrong line of the table (Verizon 3), drivers left out (3M 3, Johnson & Johnson 1), a margin calculated for American Express (2), and no conclusion for Boeing (1).
- FinanceBench does not always use the same formula: for inventory turnover the average inventory for Johnson & Johnson and the inventory at the end of the year for AES, and for the quick ratio two different formulas for Amcor and Verizon. Claude suggests a new marking rule for this. Not decided yet.
- The student agreed with D69. Notebooks 25 and 26, the plan and this log are committed and pushed at the student's request.
- Downloaded the reports of JPMorgan 2022 (382 pages), PayPal 2022 (134) and Adobe 2022 (99) from the FinanceBench GitHub page. The first try, from the companies' own links, saved no files. The cause was not checked.
- Claude worked out the right answers from the reports before asking Gemini. For PayPal's working capital the balance sheet (page 61) gives $12,416 million. FinanceBench says $1.6 billion, because it leaves out cash and short-term investments. With D69 both count.
- Claude created and ran `27_banks_and_calculator.ipynb` (69 answers, 156 requests). Parts 1 to 3 of the rule D70 pass: no arithmetic mistakes, American Express and JPMorgan 6 of 6, and no wrong "not useful" for PayPal and Adobe.
- Part 4 fails: 25 of 39 old answers right (10 partly, 4 wrong), and 12 of 15 new ones, against 13 of 15 with the app's prompt. So the calculator is not added to the app, and part 5 was not run.
- Counting four answers that were close to right would give 29 of 39, but the new questions would still fail.
- Gemini often calculates correctly and then does not use the result. Boeing: 2 of 3 answers still say "not useful". Adobe: 2 of 3 still say "improving" after calculating a drop.
- The app's prompt got JPMorgan right 6 of 6 times without the line about banks. It said "not found" for Adobe 2 of 3 times, although the right page was sent.
- Claude had guessed that PayPal would be the hardest. It was right 12 of 12 times, and Adobe was the hardest.
- The student agreed with D71. Notebook 27, the plan and this log are committed and pushed at the student's request.
- Claude created and ran `28_year_check.ipynb` (D72). It used 48 requests, not the 24 that Claude had announced, because each new question is also rewritten for the search.
- False alarms on 74 right answers: version A 4 (5.4%, from two questions), version B none.
- Claude wrote 24 questions about years that the reports have no number for. Gemini said "not found" 23 times. For AES it gave $11,141 million for 2011, which is the revenue of 2021.
- Version A catches this mistake and the old American Express mistake. Version B catches neither, because the year is somewhere else in the 20 pages.
- So neither version passes the rule, and two wrong-year answers are too few to judge the second part. The year check is not added to the app now. Claude suggests measuring version A again on the new questions of Step 5 part 5. Not decided yet.
- The student agreed with D73. Notebook 28, the plan and this log are committed and pushed at the student's request.
- Claude wrote 16 new questions in `29_new_questions.ipynb`, with the answers and pages from the reports. The app has not seen them yet.
- The student checked four of the answers in the reports (Amcor, PepsiCo, Best Buy and Pfizer) and says that all four are correct. The other 12 were only checked by Claude. From now on the questions and answers are locked.
- The student agreed to commit and push notebook 29 before the test, and to run the test today instead of waiting for the new free limit. About 420 of 500 requests are used (an estimate), and the test needs about 64. Every answer is saved at once, so if the limit is reached, only the missing answers are asked tomorrow.
- The student guessed that the edge cases would be the hardest group. Claude guessed the same, with Boeing as the hardest question and the spelling mistakes as the easiest.
- Claude ran the 16 new questions 3 times with the app's prompt and 20 pages. All 48 answers are saved. Claude marked them while knowing the right answers, so this is not blind marking.
- Result: 10 of the 12 questions with an answer are right all 3 times (we expected 8 or 9). All 4 questions with no answer are right all 3 times. New areas and edge cases score the same: 5 of 6 each. So both guesses were wrong: Boeing was right 3 of 3 times, and the question with spelling mistakes was not answered.
- The two misses are both about PepsiCo. Auditor: partly right 3 times, because the year 1990 is missing. Research and development: "not found" 3 times, although page 76 has $771 million. In both cases the search did not put the right page in the 20 pages: it is at place 191 and 109. The spelling mistakes are not the cause: the plain question puts page 76 at place 72 with the mistakes and 79 without them.
- When Claude put the right page in by hand, Gemini answered both questions correctly, but only once each. The other 4 of these 6 requests failed, because the free limit of 500 requests was reached (Google's error message says so). They run after the limit resets.
- Year check A: no false alarms on the 31 right answers that name a page (for 22 of them the question has a year). Together with notebook 28 that is 4 of 105, or 3.8%. There was no new wrong year, so we still cannot judge if it catches enough mistakes.
- The number check that is already in the app warned on 10 of these 31 right answers. The reasons: a number from another of the 20 pages, a number that Gemini calculated, and the "20" of "FY20".
- The answer key for Best Buy was not complete: the report also gives $1,014 million as the cash that was paid (page 42). All 3 answers give both numbers and count as right. The key was not changed.

### 2027-01-02

- After the free limit was reset, Claude ran the 4 missing tries of notebook 29. With the right page put in by hand, Gemini answers both PepsiCo questions correctly, 3 of 3 times each. So the search is the only cause of the two misses.
- Notebook 29 is finished, with a summary. Step 5 part 5 is done. The student has not yet checked Claude's mark for Best Buy.
- The student agreed with D76. Notebook 29, the plan and this log were committed and pushed before the test.
- Claude created and ran `30_word_search_20_pages.ipynb` (20 requests). The computer picked random pages, and Claude wrote 20 new questions from them before any search.
- Result, right page in the 20 pages: A (by meaning) 55 of 63 old and 17 of 20 new questions, B (15 by meaning, 5 by words) 57 and 18, C (shared ranking) 56 and 18. B and C find 2 and 1 more old questions than A, and the rule asked for 3. So by the rule we do not switch.
- B wins 3 questions and loses none. That can still be luck: about 1 chance in 8 if A and B are equally good.
- No version finds PepsiCo page 76 (research and development). It is at place 109 by meaning and 34 by words.
- Claude suggests keeping A, and fixing the number check next, because it warned on 10 of 31 right answers. Not decided yet.
- The student agreed with D77. Notebook 30, the plan and this log are committed and pushed at the student's request.
- The student agreed with D78. Claude created and ran `31_number_check.ipynb` (no Gemini requests), with 105 right answers and 425 planted mistakes.
- Result, false alarms and caught mistakes: A (named page, now) 39.0% and 95.8%, B (all 20 pages) 14.3% and 75.1%, C (B with calculations) 8.6% and 74.6%. The rule asked for at most 10% and at least 90%, so no version passes and A stays for now.
- Reason: short whole numbers. A random number like 47 is on the 20 pages in 67% of the tries, a number like 4,731 in 1%.
- Claude tried one more idea after seeing these results, D: long numbers on all 20 pages, short numbers only on the named page, calculations accepted. It gives 15.2% and 93.9%. It was made after seeing these answers, so these scores are not a fair test, and it does not pass either.
- On answers marked wrong, A warns on 5 of 10, and B and C on 1 of 10. Most wrong answers use real numbers from the pages, so a number check cannot find them.
- The student agreed with D79. Notebook 31, the plan and this log are committed and pushed at the student's request.
- Claude created and ran `32_last_number_check.ipynb` (D79, 40 requests). The right answers and the code of version E were written before Gemini was asked.
- The app answers 17 of these 20 questions right both times (34 of 40 answers). Of the other 6 answers 5 are "not found" and 1 is wrong. In all three questions the right page was not in the 20 pages. Claude marked them while knowing the right answers.
- Together with notebook 29: 27 of 32 new questions with an answer are right every time, and all 5 misses come from the search.
- Number check on 59 right answers and 230 planted mistakes: A 13.6% false alarms and 93.9% caught, E 5.1% and 92.6%. E passes the rule of D79, so it goes into the app.
- These answers are easier than those of notebook 31. On those 105 answers E warns on 11.4% and A on 39.0%. That is not a fair test for E, because it was made after seeing them.
- The student agreed to put version E in `check_reply.py` in four small steps, and types the code. Notebook 32, the plan and this log are committed and pushed at the student's request.
- The student typed step 1 of the new number check (`write_years_in_full` in `check_reply.py`). It works, and the 11 tests of `check_reply.py` and `answer.py` pass.
- Before giving step 2, Claude tested the notebook code with unusual numbers and found two problems: "31.12.2022" makes it crash, and a made-up 0 is always accepted. The code for the app fixes both, and all scores of notebook 32 stay the same.
- The student typed step 2 (`to_float`, `count_decimals` and `can_calculate`). It works, and the 11 tests still pass. With this typed code, Claude's code for step 3 gives the same scores as notebook 32: 3 of 59 false alarms and 213 of 230 planted mistakes caught.
- The student typed step 3a (`is_short` and `find_missing`). It works, and the 11 tests still pass.
- At the student's request, Claude made the changes of step 3b in `check_reply.py` and `answer.py`. The app now uses the new number check. On the answers of notebook 32 it gives the same result: 3 of 59 false alarms and 213 of 230 planted mistakes caught.
- As expected, 4 old tests in `test_check_reply.py` fail now, because they call `check_page` without the question. They are changed in step 4.
- At the student's request, Claude changed the 4 old tests in `test_check_reply.py` (they now give the question to `check_page`) and added 6 new ones. All 48 tests of the project pass. On a copy, Claude broke the code on purpose in 7 ways, and each time exactly one test failed.
- Claude ran the whole app on 4 Boeing questions (8 requests). Revenue, backlog divided by revenue (6.07) and employees are right, with the check "OK". A question about buying Netflix gives "not found". 4 planted wrong numbers in these answers all get a warning. This is only a small check that the parts work together, not a new score.
- Step 5 part 7 is done. The new number check, its tests, the plan and this log are committed and pushed at the student's request.
- The student answered why a second score on the same questions is less honest: it is not blind any more, because we know what to test. That is right.
- The student asked Claude to do all five steps of the final test (D80). The computer picked 16 reports with 18 questions. 11 of them need a calculation, much more than in our 51 questions.
- Claude downloaded the 16 reports from the FinanceBench GitHub page (2,113 pages, 6,471 chunks) and made the embeddings.
- Before Gemini saw a question, Claude worked out all 18 answers again from the report pages. They all agree with FinanceBench, so the key was not changed.
- Claude created and ran `33_final_test.ipynb` (D80, 78 requests). The app was not changed. Final score: 10 of 18 questions are right all 3 times: 5 of 7 simple ones and 5 of 11 with a calculation. Of the 54 answers 36 are right, 1 partly right, 10 wrong and 7 "not found". Claude had expected 11 or 12 of 18.
- In 9 of the 10 wrong answers Gemini used the right numbers and calculated wrongly. In the other one (Netflix) it used a wrong formula.
- The search found all the pages for 16 of 18 questions. For the two Activision Blizzard questions one page was at place 32 and 22. With that page put in by hand, only 2 of 6 answers are right, because Gemini then calculates wrongly.
- The new number check warned on 12 of 36 right answers (33%), much more than the 5.1% of notebook 32, because it cannot check a calculation with more than one step. It warned on 8 of the 10 wrong answers.
- Two marks were close: General Mills (54.01% instead of 54.03%, marked right because the question asks for 0.54) and one Ulta Beauty answer (right, but with a stock symbol that is not in the report, marked partly right). If the Ulta Beauty answer counted as right, the score would be 11 of 18. Claude marked while knowing the answers, and the student has not checked any marks yet.
- The student agreed to commit and push notebook 33, the plan and this log, and then to see the plan for Step 6. The student did not say how to mark the Ulta Beauty answer, so it stays partly right.
