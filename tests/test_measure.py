from measure import count_found, found_right_page, get_right_pages

question = {
  "doc_name": "BOEING",
  "evidence": [{"evidence_page_num": 7}, {"evidence_page_num": 7}, {"evidence_page_num": 9}],
}


def test_get_right_pages_counts_from_1():
  assert get_right_pages(question) == [8, 10]


def test_found_right_page_needs_the_right_report():
  assert found_right_page(question, [{"report": "BOEING", "page": 10}])
  assert not found_right_page(question, [{"report": "AMD", "page": 10}])
  assert not found_right_page(question, [{"report": "BOEING", "page": 9}])


def test_count_found_only_looks_at_the_best_5():
  wrong = {"report": "BOEING", "page": 1}
  right = {"report": "BOEING", "page": 8}

  in_place_5 = [wrong, wrong, wrong, wrong, right]
  in_place_6 = [wrong, wrong, wrong, wrong, wrong, right]

  assert count_found([question, question], [in_place_5, in_place_6]) == 1