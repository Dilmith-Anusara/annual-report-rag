from splitter import max_tokens, split_by_page, split_by_size
from token_counter import count_tokens

def test_split_by_page_skips_blank_pages():
  pages = [
    {"report": "TEST_REPORT", "page": 1, "text": "Net income went up."},
    {"report": "TEST_REPORT", "page": 2, "text": "   \n  "},
    {"report": "TEST_REPORT", "page": 3, "text": "Sales went down."},
  ]

  chunks = split_by_page(pages)

  assert len(chunks) == 2
  assert chunks[1]["page"] == 3

def test_split_by_size_makes_chunks_that_fit():
  long_text = "Net income went up this year.\n" * 200
  pages = [{"report": "TEST_REPORT", "page": 1, "text": long_text}]

  chunks = split_by_size(pages)

  assert len(chunks) > 1

  for chunk in chunks:
    assert count_tokens(chunk["text"]) <= max_tokens

def test_split_by_size_keeps_every_line():
  lines = []

  for number in range(200):
    lines.append("This is line number " + str(number))

  pages = [{"report": "TEST_REPORT", "page": 1, "text": "\n".join(lines)}]

  chunks = split_by_size(pages)

  chunk_lines = []

  for chunk in chunks:
    chunk_lines = chunk_lines + chunk["text"].splitlines()

  assert len(chunks) > 1

  for line in lines:
    assert line in chunk_lines

def test_split_by_size_copies_the_latest_years():
  year_line = "(in millions)      2022      2021"

  lines = [
    "Old table      2019      2018",
    year_line,
    "Less: 2018/2019 program      30      20",
  ]

  for number in range(100):
    lines.append("Product " + str(number) + "      500      400")

  pages = [{"report": "TEST_REPORT", "page": 1, "text": "\n".join(lines)}]

  chunks = split_by_size(pages)

  assert len(chunks) > 1

  for chunk in chunks:
    assert year_line in chunk["text"]

def test_split_by_size_never_mixes_reports():
  pages = [
    {"report": "AMCOR", "page": 1, "text": "Amcor sells packaging."},
    {"report": "AMD", "page": 1, "text": "AMD sells computer chips."},
  ]

  chunks = split_by_size(pages)

  assert len(chunks) == 2
  assert "Amcor" not in chunks[1]["text"]

def test_split_by_size_shares_lines_between_pages():
  pages = [
    {"report": "AMD", "page": 1, "text": "Sales went up because"},
    {"report": "AMD", "page": 2, "text": "we sold more chips."},
  ]

  chunks = split_by_size(pages)

  assert len(chunks) == 2
  assert "Sales went up because" in chunks[1]["text"]