"""LLM path tests with a fake LLM API (no key or network needed, so they run in Jenkins)."""
import httpx
import pytest

from app import rag


class FakeResponse:
    def __init__(self, content, status=200, finish_reason="stop"):
        self.content, self.status_code, self.finish_reason = content, status, finish_reason

    def raise_for_status(self):
        if self.status_code >= 400:
            raise httpx.HTTPStatusError("error", request=None, response=None)

    def json(self):
        return {"choices": [{"message": {"content": self.content}, "finish_reason": self.finish_reason}]}


@pytest.fixture
def fake_llm(monkeypatch):
    """Turn the LLM on and record what is sent to it; set .reply to choose the answer."""
    calls = []
    state = {"reply": "Answer: etcd stores cluster state.", "status": 200, "finish": "stop"}

    def fake_post(url, headers, json, timeout):
        calls.append({"url": url, "headers": headers, "json": json})
        return FakeResponse(state["reply"], state["status"], state["finish"])

    monkeypatch.setattr(rag, "LLM_API_KEY", "test-key")
    monkeypatch.setattr(rag.httpx, "post", fake_post)
    state["calls"] = calls
    return state


def test_llm_answer_is_returned_with_sources(fake_llm):
    result = rag.answer("Which component of the Kubernetes control plane stores cluster state?")
    assert result["mode"] == "llm"
    assert result["answer"] == "Answer: etcd stores cluster state."
    assert result["sources"]
    sent = fake_llm["calls"][0]
    assert sent["headers"]["Authorization"] == "Bearer test-key"
    assert "etcd" in sent["json"]["messages"][1]["content"]  # retrieved excerpts are in the prompt


def test_gpt_oss_gets_low_reasoning_effort(fake_llm, monkeypatch):
    monkeypatch.setattr(rag, "LLM_MODEL", "openai/gpt-oss-20b")
    rag.answer("What is the role of an init container?")
    assert fake_llm["calls"][0]["json"]["reasoning_effort"] == "low"


def test_llm_i_dont_know_becomes_no_match(fake_llm):
    # "meaning of life" slips past word matching ("means" in a runbook, "Life Cycle" on a slide);
    # the LLM sees the excerpts are unrelated and says so -> no answer, no misleading sources.
    fake_llm["reply"] = "I don't know."
    result = rag.answer("what is the meaning of life")
    assert result["mode"] == "no_match"
    assert result["sources"] == []


def test_llm_failure_falls_back_to_docs(fake_llm):
    fake_llm["status"] = 429  # e.g. free-tier rate limit hit during a load test
    result = rag.answer("My pod keeps restarting with CrashLoopBackOff")
    assert result["mode"] == "fallback"
    assert "LLM unavailable" in result["answer"]
    assert "crashloopbackoff.md" in result["answer"]


def test_empty_llm_reply_falls_back(fake_llm):
    fake_llm["reply"] = ""
    assert rag.answer("How do Ansible handlers work?")["mode"] == "fallback"


def test_cut_off_answer_is_marked(fake_llm):
    fake_llm["reply"], fake_llm["finish"] = "1. Check the logs\n2. Run", "length"
    assert "cut off" in rag.answer("My pod keeps restarting with CrashLoopBackOff")["answer"]
