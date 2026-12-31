from answer import answer_question

pages = [{"report": "BOEING", "page": 6, "text": "Revenue was $66,608 million in 2022."}]
results = [{"report": "BOEING", "page": 6}]
question = "What was the revenue?"


class FakeReply:
  def __init__(self, text):
    self.text = text


class FakeModels:
  def __init__(self, text):
    self.text = text

  def generate_content(self, model, contents):
    self.prompt = contents

    return FakeReply(self.text)


class FakeClient:
  def __init__(self, text):
    self.models = FakeModels(text)


def test_answer_question_gives_the_answer_the_page_and_the_check():
  client = FakeClient("Answer: Revenue was $66,608 million.\nPage: [page 6]")

  result = answer_question(question, "Boeing", results, pages, client)

  assert result == {"answer": "Revenue was $66,608 million.", "page": 6, "check": "OK"}


def test_answer_question_sends_the_company_the_page_and_the_question():
  client = FakeClient("Answer: Revenue was $66,608 million.\nPage: [page 6]")

  answer_question(question, "Boeing", results, pages, client)
  prompt = client.models.prompt

  assert "annual report of Boeing" in prompt
  assert "[page 6]\nRevenue was $66,608 million in 2022." in prompt
  assert "Question: What was the revenue?" in prompt


def test_answer_question_finds_not_found_inside_a_longer_reply():
  client = FakeClient("Answer: The pages do not show this.\nPage: Not found")

  result = answer_question(question, "Boeing", results, pages, client)

  assert result == {"answer": "not found", "page": 0, "check": "nothing to check"}


def test_prompt_has_no_example_line_to_copy():
  client = FakeClient("not found")

  answer_question(question, "Boeing", results, pages, client)

  for line in client.models.prompt.splitlines():
    assert not line.startswith("Answer:")
