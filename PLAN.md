# Project plan

**Goal:** an app where you ask a question about a company's annual report and get the correct answer with its page number.

This is a personal project to practise coding and learn about AI.

**How this plan changes:** at the end of each step we ask what we learned and what we missed. If something new is needed, it is added here with the reason, and logged in `PROJECT_LOG.md`.

**We are here:** Step 5 is done, Step 6 is next

---

## Step 1: Read
Get clear text out of the reports.

- [x] 1. Open a report
- [x] 2. Read one page, then every page
- [x] 3. Check the text for problems
- [x] 4. Choose the better version of each page *(added after checks showed that tables get mixed up in one version and letters go missing in the other)*
- [x] 5. Write tests for choosing the version
- [x] 6. Find and read all five reports
- [x] 7. Save everything to one file

**Done when:** one file holds all 1,230 pages, each with its report name and page number.

## Step 2: Split
Cut the text into pieces that are easy to search.

- [x] 1. Look at how long the pages are
- [x] 2. Start simple: one page = one piece, skipping blank pages
- [x] 3. Try smaller pieces, where neighbours share a few lines, including from one page to the next
- [x] 4. Check how often tables get cut in half, and find a way to keep the years with their numbers
- [x] 5. Write the tests that are still missing: text from one report never ends up in another, and neighbouring pages share lines

**Done when:** there are at least two ways of splitting to compare in Step 3.

## Step 3: Search
Find the right page for a question.

- [x] 1. Search by matching words, and measure how often it finds the right page for the 30 questions. This is the first score to beat
- [x] 2. Search by meaning: learn how it works, test whether we need a vector database, and store the chunks in one (Chroma)
- [x] 3. Measure search by meaning in the same way, and compare the two
- [x] 4. Try to improve the search
  - [x] 4a. Try different embedding models *(kept `bge-small` with 10 of 30. Granite found 12 and Qwen 13, and our rule asked for 15. Both can be tested again in part 6)*
  - [x] 4b. Combine word search and search by meaning *(tested two ways, and both made the score worse, so we do not combine them)*
  - [x] 4c. Try a second model that reads the question and a chunk together (a reranker) *(found 19 and 18 of 30 instead of 17, and our rule asked for 20, so we do not use it)*
  - [x] 4d. Compare the ways of splitting: one chunk per page in the results, whole pages, and bigger chunks (800 tokens) *(all found 18 or 19 of 30 instead of 17, and our rule asked for 20, so we keep chunks of 400 tokens. We do show only one chunk per page, because that can never lose a page: 19 of 30)*
  - [x] 4e. Rewrite the question with an AI model before searching, so that it uses words that are on the page *(Qwen with rewriting finds 17 of 30, and 19 with one chunk per page, the best so far)*
- [x] 5. Test whether the user needs to choose a company
  - [x] 5a. Search only in the right company's report (a filter) *(finds 19 and 19 of 30, the same as without the filter)*
  - [x] 5b. Take the company name out of the questions, and search with and without the filter *(7 of 30 without the filter and 14 with it, so the app asks the user to choose a company)*
  - [x] 5b, extra test: give Gemini the name of the chosen company when the question does not have it *(17 of 30 instead of 14, exactly what our rule asked for, so we use it and check it again in part 6)*
  - [x] 5c. Try word search again, with the filter *(together with search by meaning, in a shared ranking, it finds 22 of 30 instead of 17, and our rule asked for 20, so we use it)*
- [x] 6. Check the best methods on 21 new questions from 7 reports we have not used, then pick the best one and write tests
  - [x] 6a. Get the 7 new reports and check that the page numbers match
  - [x] 6b. Make the embeddings and rewrite the 21 questions
  - [x] 6c. Run the check once *(search by meaning only finds 12 of 21, the shared ranking 11. So 22 of 30 did not hold, and we use search by meaning only, with Replace)*
  - [x] 6d. Write the final search in `learning/search.py` and `learning/rewrite.py`, with tests
  - [x] 6e. Review Step 3

**Done when:** there is a results table and a choice based on it.

## Step 4: Answer
Get a correct answer with a page number.

- [x] 4a. Get the first answer: send one question and the 10 whole pages found to Gemini
- [x] 4b. Tell it to use only those pages, and to say "not found" if the answer is not there. Test this with questions that have no answer in the report
- [x] 4c. Check that the page it names is one of the pages we sent, and that the numbers in the answer are on it
- [x] 4d. Experiment: can Gemini read the pie chart on American Express page 6 correctly? *(yes, all 4 numbers in 3 of 3 rounds. We add them in 4e)*
- [x] 4e. Write `learning/answer.py`, with tests. Wait and try again when Gemini is too busy, also in `rewrite.py`. Add the chart numbers to page 6 of American Express
  - [x] `learning/gemini.py`: connect to Gemini, and try again when it is busy. Use it in `rewrite.py` too
  - [x] `learning/report_pages.py`: load the pages, add the chart numbers, and join the pages we found into one text
  - [x] `learning/check_reply.py`: take the answer and the page number out of Gemini's reply, and check them
  - [x] `learning/answer.py`: write the prompt, ask Gemini, and give back the answer, its page and our check
  - [x] Tests for each file before starting the next one
- [x] 4f. Review Step 4 on real answers *(of 10 questions: 4 right, 2 partly right, 3 wrong or not found, 1 not clear. Both questions with no answer got "not found")*

**Done when:** you choose a company, type a question, and get an answer with its page, or "not found".

## Step 5: Measure and improve
Find out how good it is, and make it better.

- [x] 1. Decide how to mark an answer right or wrong. Some answers are only partly right, and some FinanceBench answers do not match the report
  - [x] 1a. Write the marking rules
  - [x] 1b. Test if a second AI model (a judge) gives the same marks as we do. Use it only if it does *(it passed with exactly 20 of 23, but in a second round its marks for our real answers changed, so we should not use it alone)*
  - [x] 1c. Decide who marks the answers *(Claude marks them without seeing which test they come from, and the student checks 10)*
- [x] 2. Run the questions to get the first score. Compare 5, 10 and 20 pages
  - [x] 2a. Run and mark all questions once *(right answers of 51: 27 with 5 pages, 28 with 10 and 37 with 20)*
  - [x] 2b. Choose the number of pages *(20 pages: 37 and 36 right in two runs, against 28 and 32 with 10 pages)*
- [x] 3. For each wrong answer, find out whether the search or the AI failed *(of 15 answers that are not right, Gemini caused 11 and the search 4)*
- [x] 4. Change one thing at a time and measure again. Start with questions that need a calculation: Gemini says "not useful" or calculates wrongly for 5 of 6. Other ideas so far: let our code do the calculations, also send the last lines of the page before, and do not warn about numbers that are already in the question, and let our code check if the year in the question is on the pages, because Gemini mixed up 2010 and 2020
  - [x] 4a. Test a prompt rule that says "calculate it" *(Gemini says "not useful" less often, but it calculates wrongly, so the score does not go up)*
  - [x] 4b. Test a calculator that Gemini can use *(no arithmetic mistakes any more, but it also calculates margins for a bank. 22 of 39 right, we wanted 25)*
  - [x] 4c. Decide how to mark an answer that uses another common formula than FinanceBench *(it also counts, if the answer shows the formula and uses it correctly)*
  - [x] 4d. Test the calculator with a better prompt: do not calculate margins for banks *(the line about banks works, but 25 of 39 is less than the 28 we wanted, so the calculator is not added to the app)*
  - [x] 4e. Test if our code can catch a wrong year *(not added: looking at the named page catches both mistakes we have, but 5.4% false alarms is over our limit of 5%. Gemini made this mistake only once in 24 new questions)*
- [x] 5. Write 10 to 20 new questions, including some with no answer in the reports
  - [x] 5a. Claude writes 16 questions, with the answer and the page *(the student asked Claude to write all of them)*
  - [x] 5b. The student checks 4 of the answers in the reports
  - [x] 5c. Lock the questions and answers before the app sees them
  - [x] 5d. Ask each question 3 times *(10 of 12 questions with an answer are right, and 4 of 4 with no answer)*
  - [x] 5e. Mark the answers, find the cause of each mistake, and count the false alarms of year check A again *(both misses come from the search. Year check A: no false alarms on 31 right answers)*
- [x] 6. Improve the search, because both misses in part 5 come from it *(tested, but not changed)*
  - [x] 6a. Write 20 new questions with only the right page, and lock them
  - [x] 6b. Compare 20 pages by meaning with two ways that also use word search *(55 of 63 old questions by meaning, 57 and 56 with word search, and our rule asked for 58)*
  - [x] 6c. Decide with our rule (D76) *(no switch: the app keeps 20 pages by meaning)*
- [x] 7. Fix the number check, because it warns on 10 of 31 right answers
  - [x] 7a. Compare three versions of the check *(none passes: fewer false alarms also means that more mistakes are missed, because short numbers such as 47 are nearly always somewhere on 20 pages)*
  - [x] 7b. Test one last version on new answers *(version E passes: 5.1% false alarms and 92.6% of the planted mistakes caught)*
  - [x] 7c. Put version E in `learning/check_reply.py`, with tests *(steps 1 to 3a typed by the student, the rest by Claude at the student's request. All 48 tests pass)*
- [x] 8. Do a final test on questions never used before *(final score: 10 of 18 questions right all 3 times. Arithmetic is the biggest problem)*
  - [x] 8a. Let the computer choose reports of companies that we never used *(16 reports with 18 questions, instead of about 5 reports, because most reports have only one question)*
  - [x] 8b. Lock the questions, the marking rules and the expected score *(we expected 11 or 12 of 18)*
  - [x] 8c. Read the new reports and make their embeddings
  - [x] 8d. Ask each question 3 times
  - [x] 8e. Mark the answers and find the cause of each miss *(9 of the 10 wrong answers are wrong arithmetic with the right numbers)*

**Done when:** there is a final score and an explanation of what improved it.

## Step 6: Share
Make a website people can use.

- [ ] 1. Build a simple page
- [ ] 2. Put it online for free
- [ ] 3. Write up the results

**Done when:** someone else can open a link and ask a question.

---

## Known limits to come back to
- Words inside pictures are not read. Of the five pages with large pictures, only American Express page 6 has numbers missing from its text. Step 4 has an experiment for it.
- A page with both a table and missing letters would have its table mixed up. None of the five reports has one.
- Keeping the years with their numbers does not work for every table. It misses tables that continue from the page before (Amcor page 28) and years that stand alone on a line (American Express page 155). It can also copy the wrong row: years that are values and not column names (PepsiCo page 86), or the years of an earlier table on the same page (Boeing page 31). If wrong years cause wrong answers in Step 4 or 5, come back to this.

## Changes to this plan
| Date | Change | Why |
|---|---|---|
| 2026-12-24 | First version | To plan every step before carrying on |
| 2026-12-24 | Skip blank pages in Step 2 | Boeing page 60 is blank, so there is nothing to search |
| 2026-12-24 | Added a picture-reading experiment to Step 4 | The numbers in the pie chart on American Express page 6 are missing from our text |
| 2026-12-25 | In Step 2 part 3, pieces also share lines from one page to the next | About 1 in 5 pages seems to start in the middle of a sentence |
| 2026-12-26 | In Step 2 part 4, also find a way to keep the years with their numbers | When Boeing page 59 was cut in two, the second half of the table had no years, company name or units |
| 2026-12-26 | In Step 3 part 4, also compare chunk sizes and numbers of shared lines | 400 tokens and 5 shared lines are only starting guesses |
| 2026-12-26 | In Step 3 part 2, also test whether we need a vector database | The student asked, and about 3,000 chunks may be few enough to search without one |
| 2026-12-26 | Named the missing tests in Step 2 part 5 | The review of part 3 showed that these two things work on our reports, but no automatic test protects them |
| 2026-12-27 | In Step 3, measure already in part 1 | Then every later idea has a first score to beat |
| 2026-12-29 | In Step 3 part 2, use the vector database Chroma | Our own search is fast enough, but the student wants to learn a vector database |
| 2026-12-29 | In Step 3 part 4, also try a different embedding model and a reranker | The student saw that wrong pages can score higher than the right one, and asked about a different embedding technique |
| 2026-12-29 | In Step 3 part 4, also test adding the company and year to each chunk | The summary of a study on FinanceBench says that adding details about each chunk to its text helped the most. We do not know yet if it helps us |
| 2026-12-29 | In Step 3 part 4, test one more embedding model (Qwen3 0.6B) | It has a much higher published score on FinanceBench than `bge-small` (75 against 62) and it should fit on the laptop |
| 2026-12-29 | In Step 3 part 4, also test rewriting the question | Some right pages do not contain the question's key words, such as "quick ratio". In a small project on GitHub this helped the most |
| 2026-12-29 | In Step 3 part 6, check the best methods on 21 new questions | We choose methods by their score on the same 30 questions, so the winner may only be lucky. New questions give a fairer check |
| 2026-12-29 | In Step 3 part 4, do 4e (rewrite the question) before 4c and 4d | All four embedding models miss the same 14 questions, and some of the right pages do not contain the question's words. A small reranker did not help in a rough test |
| 2026-12-30 | In Step 3 part 4d, test one chunk per page, and do not test adding the company and year or other numbers of shared lines | For 12 to 15 of the 30 questions the best 5 hold the same page more than once. Only 3 to 7 of the 150 best results come from the wrong company, so adding the company cannot help much. Fewer tests leave less room for luck |
| 2026-12-30 | In Step 4 part 3, also test how to give the right page number for lines shared from the page before | The review of Step 3 part 4 found a chunk labelled page 50 whose answer is really on page 49. 1,199 of the 3,038 chunks start with lines from the page before |
| 2026-12-30 | In Step 3 part 5b, also test giving Gemini the name of the chosen company | Without company names we find 14 of 30 in the right report, and 19 with them. The app knows the name once the user chooses a company |
| 2026-12-30 | Use word search again, together with search by meaning | We dropped it in part 4b. With rewritten questions and only the chosen company's report it helps: 22 of 30 instead of 17 |
| 2026-12-30 | Do not use word search after all | On the 21 new questions the shared ranking finds 11 and search by meaning only 12, so its high score on the first 30 questions was probably partly luck |
| 2026-12-30 | In Step 4 part 1, test giving Gemini 5, 10 and 20 pages | The right page is in the best 5 for 29 of all 51 questions, and in the best 20 for 44. Gemini can read 20 pages, but we do not know if more pages give better answers |
| 2026-12-30 | In Step 4, send whole pages to Gemini. Move the test of 5, 10 and 20 pages to Step 5 | Whole pages always have the right page number. And we can only compare answers after we decide how to mark them |
| 2026-12-30 | In Step 4, add the chart numbers in part 4e instead of 4d | Gemini reads them correctly, but changing the page text would also change some chunks, so their saved embeddings would no longer match. The numbers can be added when we send the page to Gemini |
| 2026-12-31 | In Step 4 part 4e, write three small files instead of one `answer.py` | One file would have four jobs. Small files are easier to read and test one by one |
| 2026-12-31 | Send Gemini 20 pages instead of 10 | In two runs it gave at least 4 more right answers of 51 and not more wrong ones |
| 2027-01-01 | In Step 5 part 4, test a calculator that Gemini can use, instead of calculating with our code afterwards | The student's idea. Gemini calculated 9 of 18 times wrongly, and with a tool it sees the result before it writes its conclusion |
| 2027-01-02 | Add a part to Step 5 to improve the search. The final test becomes part 7 | Both misses on the new questions come from the search: the right page was not in the 20 pages |
| 2027-01-02 | Add a part to Step 5 to fix the number check. The final test becomes part 8 | It warned on 10 of 31 right answers, and people stop reading warnings that are often wrong |
