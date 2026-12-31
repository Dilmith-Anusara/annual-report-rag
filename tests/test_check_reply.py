from check_reply import check_page, get_answer, get_numbers, get_page

pages = [
  {"report": "BOEING", "page": 6, "text": "Revenue was $66,608 million in 2022."},
  {"report": "BOEING", "page": 7, "text": "Boeing has 156,000 employees."},
]

results = [{"report": "BOEING", "page": 6}]


def test_get_numbers_removes_the_last_dot():
  assert get_numbers("It was $66,608 million, or 9.5%, in 2022.") == ["66,608", "9.5", "2022"]


def test_get_answer_and_get_page_read_the_two_lines():
  reply = "Answer: Revenue was $66,608 million.\nPage: [page 6]"

  assert get_answer(reply) == "Revenue was $66,608 million."
  assert get_page(reply) == 6


def test_get_page_is_0_without_a_page_number():
  assert get_page("Answer: I am not sure.\nPage: none") == 0


def test_check_page_is_ok_when_all_numbers_are_on_the_page():
  assert check_page("It was $66,608 million in 2022.", 6, results, pages) == "OK"


def test_check_page_notices_a_wrong_number():
  assert check_page("It was $77,000 million in 2022.", 6, results, pages) == "CHECK: not on this page: 77,000"


def test_check_page_notices_a_page_we_did_not_send():
  assert check_page("Boeing has 156,000 employees.", 7, results, pages) == "WRONG: we did not send this page"


def test_check_page_says_when_there_are_no_numbers():
  assert check_page("Revenue went up.", 6, results, pages) == "NO NUMBERS: read the page yourself"
