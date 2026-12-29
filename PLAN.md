# Project plan

**Goal:** an app where you ask a question about a company's annual report and get the correct answer with its page number.

This is a personal project to practise coding and learn about AI.

**How this plan changes:** at the end of each step we ask what we learned and what we missed. If something new is needed, it is added here with the reason, and logged in `PROJECT_LOG.md`.

**We are here:** Step 3, part 3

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
- [ ] 3. Measure search by meaning in the same way, and compare the two
- [ ] 4. Try to improve the search: combine both searches, try a different embedding model, and try a second model that reads the question and a chunk together (a reranker). Also compare the ways of splitting, including different chunk sizes and numbers of shared lines
- [ ] 5. Test whether the user needs to choose a company
- [ ] 6. Pick the best one and write tests

**Done when:** there is a results table and a choice based on it.

## Step 4: Answer
Get a correct answer with a page number.

- [ ] 1. Send a question and the pages found to Gemini
- [ ] 2. Tell it to use only those pages, and to say "not found" if the answer is not there
- [ ] 3. Check that the page numbers it gives are right
- [ ] 4. Experiment: can Gemini read the pie chart on American Express page 6 correctly? If yes, add what it reads to that page's text
- [ ] 5. Write tests

**Done when:** you can type a question and get an answer with its page.

## Step 5: Measure and improve
Find out how good it is, and make it better.

- [ ] 1. Decide how to mark an answer right or wrong
- [ ] 2. Run the 30 questions to get the first score
- [ ] 3. For each wrong answer, find out whether the search or the AI failed
- [ ] 4. Change one thing at a time and measure again
- [ ] 5. Write 10 to 20 new questions, including some with no answer in the reports
- [ ] 6. Do a final test on questions never used before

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
