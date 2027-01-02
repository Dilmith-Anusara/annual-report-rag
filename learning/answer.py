from check_reply import check_page, get_answer, get_page
from gemini import ask_gemini
from report_pages import join_pages

instructions = """Use only the pages above. Do not use anything you know from somewhere else.
If the answer is not on these pages, write only: not found
If it is, answer in one or two sentences, with the numbers written exactly as on the page.
Then name the one page that shows the answer best, using the page number in square brackets.
Write your reply on two lines. The first line starts with "Answer:" and the second line starts with "Page:"."""


def make_answer_prompt(question, company, pages_text):
  start = "Here are pages from the annual report of " + company + ".\n\n"

  return start + pages_text + "Question: " + question + "\n" + instructions


def answer_question(question, company, results, pages, client):
  pages_text = join_pages(results, pages)
  prompt = make_answer_prompt(question, company, pages_text)
  reply = ask_gemini(prompt, client)

  if "not found" in reply.lower():
    return {"answer": "not found", "page": 0, "check": "nothing to check"}

  answer = get_answer(reply)
  page_number = get_page(reply)
  check = check_page(answer, page_number, results, pages, question)

  return {"answer": answer, "page": page_number, "check": check}
