from report_pages import add_chart_numbers, get_page_text, join_pages


def make_pages():
  return [
    {"report": "AMD", "page": 6, "text": "AMD page"},
    {"report": "BOEING", "page": 6, "text": "Boeing page"},
    {"report": "BOEING", "page": 7, "text": "Next page"},
  ]


def test_add_chart_numbers_changes_only_the_right_page():
  pages = make_pages()
  charts = [{"report": "BOEING", "page": 6, "text": "Planes: 40%"}]

  add_chart_numbers(pages, charts)

  assert pages[0]["text"] == "AMD page"
  assert pages[1]["text"] == "Boeing page\nPlanes: 40%"
  assert pages[2]["text"] == "Next page"


def test_get_page_text_uses_the_right_report():
  pages = make_pages()

  assert get_page_text("BOEING", 6, pages) == "Boeing page"
  assert get_page_text("BOEING", 99, pages) == ""


def test_join_pages_keeps_the_order_and_the_page_numbers():
  pages = make_pages()
  results = [
    {"report": "BOEING", "page": 7},
    {"report": "BOEING", "page": 6},
  ]

  text = join_pages(results, pages)

  assert text == "[page 7]\nNext page\n\n[page 6]\nBoeing page\n\n"
