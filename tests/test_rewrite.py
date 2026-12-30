from rewrite import make_prompt


def test_make_prompt_has_the_question_and_the_company():
  prompt = make_prompt("What was the tax rate?", "Boeing")

  assert prompt.endswith("Question: What was the tax rate?\nCompany: Boeing")