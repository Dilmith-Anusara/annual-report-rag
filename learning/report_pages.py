import json


def add_chart_numbers(pages, charts):
  for chart in charts:
    for page in pages:
      if page["report"] == chart["report"] and page["page"] == chart["page"]:
        page["text"] = page["text"] + "\n" + chart["text"]

def load_pages():
  with open("data/pages.json", "r", encoding="utf-8") as file:
    pages = json.load(file)

  with open("data/chart_numbers.json", "r", encoding="utf-8") as file:
    charts = json.load(file)

  add_chart_numbers(pages, charts)

  return pages

def get_page_text(report, page_number, pages):
  for page in pages:
    if page["report"] == report and page["page"] == page_number:
      return page["text"]

  return ""


def join_pages(results, pages):
  all_text = ""

  for result in results:
    page_text = get_page_text(result["report"], result["page"], pages)
    all_text = all_text + "[page " + str(result["page"]) + "]\n" + page_text + "\n\n"

  return all_text

