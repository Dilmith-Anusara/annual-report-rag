import pytest
from google.genai.errors import ClientError, ServerError

from gemini import ask_gemini

class FakeReply:
  text = " The answer is 5. \n"

class FakeModels:
  def __init__(self, failures, error):
    self.failures = failures
    self.error = error
    self.calls = 0

  def generate_content(self, model, contents):
    self.calls = self.calls + 1

    if self.calls <= self.failures:
      raise self.error

    return FakeReply()

class FakeClient:
  def __init__(self, failures, error=ServerError(503, {})):
    self.models = FakeModels(failures, error)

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


def test_ask_gemini_tries_again_after_too_many_requests():
  client = FakeClient(failures=2, error=ClientError(429, {}))

  assert ask_gemini("What is 2 + 3?", client, wait=0) == "The answer is 5."
  assert client.models.calls == 3


def test_ask_gemini_does_not_repeat_other_mistakes():
  client = FakeClient(failures=2, error=ClientError(400, {}))

  with pytest.raises(ClientError):
    ask_gemini("What is 2 + 3?", client, wait=0)

  assert client.models.calls == 1
