import pymupdf
from page_reader import count_characters, read_page

def test_count_characters_ignore_spaces():
  normal = "net income"
  with_extra_spaces = "net        income"

  assert count_characters(normal) == 9
  assert count_characters(with_extra_spaces) == 9

def test_read_page_does_not_lose_letters():
  report = pymupdf.open("data/pdfs/AMERICANEXPRESS_2022_10K.pdf")
  page = report[176]

  text = read_page(page)

  assert "election" in text
  assert "electon" not in text

def test_read_page_uses_sorted_text_for_tables():
  report = pymupdf.open("data/pdfs/BOEING_2022_10K.pdf")
  page = report[58]

  text = read_page(page)

  assert text == page.get_text(sort=True)