import torch

from search import keep_one_per_page, keep_one_report, search

chunks = [
  {"report": "AMD", "page": 1, "text": "first"},
  {"report": "BOEING", "page": 2, "text": "second"},
  {"report": "AMD", "page": 1, "text": "third"},
  {"report": "AMD", "page": 3, "text": "fourth"},
]


class FakeModel:
  def encode(self, text):
    return text

  def similarity(self, text_embedding, scores):
    return torch.tensor([scores])


def test_keep_one_report():
  assert keep_one_report(chunks, "AMD") == [chunks[0], chunks[2], chunks[3]]


def test_keep_one_per_page_keeps_the_first():
  assert keep_one_per_page(chunks) == [chunks[0], chunks[1], chunks[3]]


def test_search_puts_the_best_page_first():
  scores = [0.2, 0.9, 0.5, 0.8]

  results = search("a question", "AMD", chunks, scores, FakeModel())

  assert results == [chunks[3], chunks[2]]


def test_search_filters_before_taking_the_best_5():
  many_chunks = []
  scores = []

  for number in range(10):
    many_chunks.append({"report": "BOEING", "page": number + 1, "text": "wrong company"})
    scores.append(0.9)

  many_chunks.append({"report": "AMD", "page": 7, "text": "right company"})
  scores.append(0.5)

  results = search("a question", "AMD", many_chunks, scores, FakeModel())

  assert results == [many_chunks[10]]
