from check_reply import can_calculate, check_page, find_missing, get_answer, get_numbers, get_page, write_years_in_full

pages = [
  {"report": "BOEING", "page": 6, "text": "Revenue was $66,608 million in 2022."},
  {"report": "BOEING", "page": 7, "text": "Boeing has 156,000 employees."},
]

results = [{"report": "BOEING", "page": 6}]
question = "What was the revenue?"


def test_get_numbers_removes_the_last_dot():
  assert get_numbers("It was $66,608 million, or 9.5%, in 2022.") == ["66,608", "9.5", "2022"]


def test_get_answer_and_get_page_read_the_two_lines():
  reply = "Answer: Revenue was $66,608 million.\nPage: [page 6]"

  assert get_answer(reply) == "Revenue was $66,608 million."
  assert get_page(reply) == 6


def test_get_page_is_0_without_a_page_number():
  assert get_page("Answer: I am not sure.\nPage: none") == 0


def test_check_page_is_ok_when_all_numbers_are_on_the_page():
  assert check_page("It was $66,608 million in 2022.", 6, results, pages, question) == "OK"


def test_check_page_notices_a_wrong_number():
  assert check_page("It was $77,000 million in 2022.", 6, results, pages, question) == "CHECK: we cannot find: 77,000"


def test_check_page_notices_a_page_we_did_not_send():
  assert check_page("Boeing has 156,000 employees.", 7, results, pages, question) == "WRONG: we did not send this page"


def test_check_page_says_when_there_are_no_numbers():
  assert check_page("Revenue went up.", 6, results, pages, question) == "NO NUMBERS: read the page yourself"


def test_write_years_in_full_changes_only_short_years():
  assert write_years_in_full("FY22, FY 20 and FY2021") == "2022, 2020 and FY2021"


def test_can_calculate_finds_a_division_but_not_a_wrong_number():
  known_numbers = ["404,381", "66,608"]

  assert can_calculate("6.07", known_numbers)
  assert not can_calculate("6.5", known_numbers)


def test_can_calculate_does_not_crash_on_a_date():
  assert not can_calculate("31.12.2022", ["404,381", "66,608"])


def test_find_missing_accepts_a_long_number_from_another_page():
  assert find_missing("It was 4,731.", "How much?", "nothing", "4,731") == []


def test_find_missing_does_not_accept_a_short_number_from_another_page():
  assert find_missing("It was 47.", "How much?", "nothing", "47") == ["47"]


def test_find_missing_accepts_a_short_number_from_the_question():
  assert find_missing("Yes, more than 20%.", "Is it more than 20%?", "nothing", "nothing") == []
