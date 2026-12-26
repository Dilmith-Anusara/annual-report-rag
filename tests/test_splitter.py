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