import json


def load_questions(reports):
  questions = []

  with open("data/financebench/financebench_open_source.jsonl", "r", encoding="utf-8") as file:
    for line in file:
      question = json.loads(line)

      if question["doc_name"] in reports:
        questions.append(question)

  return questions


def get_right_pages(question):
  right_pages = []

  for evidence in question["evidence"]:
    page_number = evidence["evidence_page_num"] + 1

    if page_number not in right_pages:
      right_pages.append(page_number)

  return right_pages


def found_right_page(question, results):
  right_pages = get_right_pages(question)

  for result in results:
    if result["report"] == question["doc_name"] and result["page"] in right_pages:
      return True

  return False


def count_found(questions, all_results):
  found = 0

  for number in range(len(questions)):
    if found_right_page(questions[number], all_results[number][:5]):
      found = found + 1

  return found