import re

from report_pages import get_page_text, join_pages


def write_years_in_full(text):
  return re.sub(r"FY ?(\d\d)(?!\d)", r"20\1", text)

def get_numbers(text):
  numbers = []

  for number in re.findall(r"\d[\d,.]*", text):
    numbers.append(number.strip(",."))

  return numbers

def to_float(number):
  if number.count(".") > 1:
    return 0

  return float(number.replace(",", ""))

def count_decimals(number):
  if "." not in number:
    return 0

  return len(number.split(".")[1])

def can_calculate(number, known_numbers):
  target = to_float(number)
  decimals = count_decimals(number)

  if target == 0:
    return False

  for first in known_numbers:
    for second in known_numbers:
      x = to_float(first)
      y = to_float(second)

      if first == second or x == 0 or y == 0:
        continue

      for result in [x - y, x / y, x / y * 100, (x - y) / y * 100]:
        if round(abs(result), decimals) == target:
          return True

  return False

def is_short(number):
  digits = re.findall(r"\d", number)

  return len(digits) <= 3 and "." not in number


def find_missing(answer, question, page_text, all_text):
  page_numbers = get_numbers(page_text)
  all_numbers = get_numbers(all_text)
  question_numbers = get_numbers(write_years_in_full(question))
  found = []
  not_found = []

  for number in get_numbers(write_years_in_full(answer)):
    if number in page_numbers:
      found.append(number)
    elif is_short(number) and number in question_numbers:
      found.append(number)
    elif not is_short(number) and number in all_numbers:
      found.append(number)
    else:
      not_found.append(number)

  missing = []

  for number in not_found:
    if not can_calculate(number, found):
      missing.append(number)

  return missing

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

def check_page(answer, page_number, results, pages, question):
  sent_pages = []

  for result in results:
    sent_pages.append(result["page"])

  if page_number not in sent_pages:
    return "WRONG: we did not send this page"

  if len(get_numbers(answer)) == 0:
    return "NO NUMBERS: read the page yourself"

  report = results[0]["report"]
  page_text = get_page_text(report, page_number, pages)
  all_text = join_pages(results, pages)
  missing = find_missing(answer, question, page_text, all_text)

  if len(missing) > 0:
    return "CHECK: we cannot find: " + ", ".join(missing)

  return "OK"