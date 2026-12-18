"""API tests. Run without LLM_API_KEY, so answers use the fallback mode (no network needed)."""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_home_page():
    r = client.get("/")
    assert r.status_code == 200
    assert "OpsMind" in r.text


def test_info_counts_runbooks():
    data = client.get("/info").json()
    assert data["runbooks"] >= 10
    assert data["chunks"] > data["runbooks"]


def test_ask_returns_answer_and_sources():
    r = client.post("/ask", json={"question": "my pod is in CrashLoopBackOff"})
    assert r.status_code == 200
    data = r.json()
    assert data["answer"]
    assert data["sources"][0]["doc"] == "crashloopbackoff.md"
    assert len(data["sources"]) <= 3
    assert data["sources"][0]["section"]


def test_ask_rejects_empty_question():
    assert client.post("/ask", json={"question": ""}).status_code == 422


def test_unrelated_question_has_no_match():
    r = client.post("/ask", json={"question": "best pizza recipe with mozzarella"})
    assert r.json()["mode"] == "no_match"


def test_ask_accepts_a_pasted_mcq_longer_than_500_chars():
    mcq = ("Which command checks that Ansible can reach every host in inventory.ini? "
           "A) ansible all -i inventory.ini -m ping  B) ansible-playbook ping all  "
           "C) ping -i inventory.ini all  D) ansible -m all ping. ") * 5
    assert len(mcq) > 500
    assert client.post("/ask", json={"question": mcq}).status_code == 200

def test_feedback_is_accepted():
    r = client.post("/feedback", json={"question": "pod keeps restarting", "helpful": True,
                                       "top_doc": "crashloopbackoff.md"})
    assert r.status_code == 200 and r.json() == {"ok": True}