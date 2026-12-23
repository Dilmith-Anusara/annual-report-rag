import pytest

from finrag import config, llm


class RateLimited(Exception):
    status_code = 429


@pytest.fixture(autouse=True)
def fake_setup(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "LLM_CACHE_FILE", tmp_path / "cache.sqlite")
    monkeypatch.setitem(config.LLM_KEYS, "groq", "fake-key")
    monkeypatch.setattr(llm.time, "sleep", lambda seconds: None)


def use_replies(monkeypatch, *replies):
    """Make the fake provider give these replies in order, raising exceptions."""
    remaining = list(replies)

    def call(prompt, system, model):
        reply = remaining.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply

    monkeypatch.setitem(llm._PROVIDERS, "groq", call)
    return remaining


def test_same_prompt_is_sent_once(monkeypatch):
    remaining = use_replies(monkeypatch, "first", "second")
    assert llm.generate("hi", provider="groq") == "first"
    assert llm.generate("hi", provider="groq") == "first"
    assert remaining == ["second"]


def test_retries_when_rate_limited(monkeypatch):
    use_replies(monkeypatch, RateLimited(), "worked")
    assert llm.generate("hi", provider="groq") == "worked"


def test_other_errors_are_not_retried(monkeypatch):
    remaining = use_replies(monkeypatch, ValueError("bad request"), "unused")
    with pytest.raises(ValueError):
        llm.generate("hi", provider="groq")
    assert remaining == ["unused"]


def test_missing_key_is_explained(monkeypatch):
    monkeypatch.setitem(config.LLM_KEYS, "groq", "")
    with pytest.raises(RuntimeError, match="GROQ_API_KEY"):
        llm.generate("hi", provider="groq")
