import pytest
from google.genai.errors import ServerError

from gemini import ask_gemini

class FakeReply:
  text = " The answer is 5. \n"

class FakeModels:
  def __init__(self, failures):
    self.failures = failures
    self.calls = 0

  def generate_content(self, model, contents):
    self.calls = self.calls + 1

    if self.calls <= self.failures:
      raise ServerError(503, {})

    return FakeReply()

class FakeClient:
  def __init__(self, failures):
    self.models = FakeModels(failures)

def test_ask_gemini_tries_again_when_gemini_is_busy():
  client = FakeClient(failures = 2)

  reply = ask_gemini("What is 2 + 3?", client, wait = 0)

  assert reply == "The answer is 5."
  assert client.models.calls == 3

def test_ask_gemini_stops_after_six_tries():
  client = FakeClient(failures=100)

  with pytest.raises(RuntimeError):
    ask_gemini("What is 2 + 3?", client, wait = 0)

  assert client.models.calls == 6