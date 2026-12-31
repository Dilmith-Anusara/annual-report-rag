import re

from report_pages import get_page_text


def get_numbers(text):
  numbers = []

  for number in re.findall(r"\d[\d,.]*", text):
    numbers.append(number.strip(",."))

  return numbers

def get_answer(reply):
  for line in reply.splitlines():
    if line.startswith("Answer:"):
      return line.replace("Answer:", "").strip()

  return reply


def get_page(reply):
  for line in reply.splitlines():
    if line.startswith("Page:"):
      numbers = get_numbers(line)

      if len(numbers) > 0:
        return int(numbers[0])

  return 0

def check_page(answer, page_number, results, pages):
  sent_pages = []

  for result in results:
    sent_pages.append(result["page"])

  if page_number not in sent_pages:
    return "WRONG: we did not send this page"

  if len(get_numbers(answer)) == 0:
    return "NO NUMBERS: read the page yourself"

  report = results[0]["report"]
  numbers_on_page = get_numbers(get_page_text(report, page_number, pages))
  missing = []

  for number in get_numbers(answer):
    if number not in numbers_on_page:
      missing.append(number)

  if len(missing) > 0:
    return "CHECK: not on this page: " + ", ".join(missing)

  return "OK"