import json
from pathlib import Path
import pymupdf
from page_reader import read_page

def load_pages():
  with open("data/pages.json", "r", encoding="utf-8") as file:
    return json.load(file)

def count_pdf_pages():
  total = 0

  for pdf_file in Path("data/pdfs").glob("*.pdf"):
    report = pymupdf.open(pdf_file)
    total = total + len(report)

  return total

def find_page(pages, report_name, page_number):
  for page in pages:
    if page["report"] == report_name and page["page"] == page_number:
      return page

def test_all_pages_are_saved():
  pages = load_pages()

  assert len(pages) == count_pdf_pages()

def test_page_number_matches_the_pdf():
  pages = load_pages()
  saved_page = find_page(pages, "AMD_2022_10K", 45)

  report = pymupdf.open("data/pdfs/AMD_2022_10K.pdf")
  pdf_page = report[44]

  assert saved_page["text"] == read_page(pdf_page)