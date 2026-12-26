from token_counter import count_tokens


def test_count_tokens():
  assert count_tokens("Net income increased") == 3
  assert count_tokens("Goodwill was $1,158 million") == 7