"""Retrieval-Augmented Generation core.

1. Markdown in docs/ is split into chunks (one per "## " section): incident runbooks
   (docs/*.md) and course material converted from the slides (docs/course/*.md).
2. Chunks are turned into TF-IDF vectors (built once, saved to index/).
3. A question is vectorised the same way; cosine similarity finds the top-k chunks.
4. The chunks + question go to an LLM (any OpenAI-compatible API, e.g. Groq).
   With no API key, we fall back to returning the best-matching runbook section.
"""
import os
import re
from pathlib import Path

import httpx
import joblib
import numpy as np
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = Path(os.getenv("DOCS_DIR", ROOT / "docs"))
INDEX_FILE = Path(os.getenv("INDEX_FILE", ROOT / "index" / "index.joblib"))

LLM_API_KEY = os.getenv("LLM_API_KEY", "")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.groq.com/openai/v1")
# Groq retired llama-3.1-8b-instant for free/developer keys on 2026-08-16; gpt-oss-20b replaced it.
LLM_MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-20b")
# gpt-oss models "think" before answering; low effort keeps answers fast and within the token budget.
LLM_REASONING_EFFORT = os.getenv("LLM_REASONING_EFFORT", "low")
IDK = "I don't know"  # the LLM is told to reply with exactly this when the excerpts don't answer
# Guardrail ("I don't know"), tuned on the course exam questions vs off-topic questions:
# the best chunk must score >= MIN_SCORE AND >= MIN_COVERAGE of the question's words must
# appear somewhere in the docs. Score alone fails: "history of the roman empire" scores 0.22
# via Git "history", but "roman" and "empire" are unknown words.
MIN_SCORE = float(os.getenv("MIN_SCORE", "0.10"))
MIN_COVERAGE = float(os.getenv("MIN_COVERAGE", "0.75"))

SYSTEM_PROMPT = (
    "You are OpsMind, a DevOps assistant for incidents and for the Software "
    "Production Engineering course (Git, Jenkins, Docker, Ansible, Kubernetes). "
    "Answer ONLY using the excerpts provided (runbooks and course slides). "
    "For troubleshooting give short numbered steps with exact commands in backticks. "
    "For concept or multiple-choice questions, state the correct answer first, then "
    "explain it, showing any calculation; go into detail only if the user asks for it. "
    "If the user refers to a question or options (A, B, C, D) that are not in their "
    "message, say they were not included and ask them to paste them; never invent "
    "options or an answer key. If asked for practice questions, base every question "
    "and answer on facts in the excerpts, give the answer key, and use only exact, "
    "valid command syntax. If the excerpts do not "
    "contain the answer, or the question is not about DevOps or the course, reply "
    "with exactly: I don't know. Do not invent commands or facts."
)


# ---------- indexing ----------

_WORD = re.compile(r"[a-z0-9][a-z0-9_.-]*[a-z0-9]|[a-z0-9]")


def _stem(word: str) -> str:
    """Tiny suffix stripper so "replacing", "replaces" and "replace" match each other."""
    for suffix in ("ing", "ed", "es", "s", "e"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3 and not word.endswith("ss"):
            return word[: -len(suffix)]
    return word


def tokenize(text: str) -> list[str]:
    """Lowercase, split into words (keeps tokens like ignore_errors, kubectl, 500m), drop stop words, stem."""
    return [_stem(w) for w in _WORD.findall(text.lower()) if w not in ENGLISH_STOP_WORDS]


def load_chunks(docs_dir: Path = DOCS_DIR) -> list[dict]:
    """Split every markdown file under docs/ into sections. Each chunk keeps its doc path."""
    chunks = []
    for path in sorted(docs_dir.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        title_match = re.search(r"^# (.+)$", text, re.M)
        title = title_match.group(1).strip() if title_match else path.stem
        sections = re.split(r"\n(?=## )", text)
        for section in sections:
            section = section.strip()
            if not section or section.startswith("# ") and "\n" not in section:
                continue
            doc = path.relative_to(docs_dir).as_posix()  # e.g. "oomkilled.md", "course/x.md"
            chunks.append({"doc": doc, "title": title, "text": section})
    return chunks


def build_index(docs_dir: Path = DOCS_DIR) -> dict:
    chunks = load_chunks(docs_dir)
    if not chunks:
        raise RuntimeError(f"No runbooks found in {docs_dir}")
    vectorizer = TfidfVectorizer(tokenizer=tokenize, token_pattern=None, lowercase=False,
                                 ngram_range=(1, 2), sublinear_tf=True)
    # Prefix the title so a chunk matches on its runbook's topic too.
    matrix = vectorizer.fit_transform(f"{c['title']}\n{c['text']}" for c in chunks)
    weights = np.array([COURSE_WEIGHT if c["doc"].startswith("course/") else 1.0 for c in chunks])
    return {"vectorizer": vectorizer, "matrix": matrix, "chunks": chunks, "weights": weights}


def save_index(index: dict, path: Path = INDEX_FILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(index, path)


_index: dict | None = None


def get_index() -> dict:
    """Load the prebuilt index (baked into the Docker image); build it if missing."""
    global _index
    if _index is None:
        _index = joblib.load(INDEX_FILE) if INDEX_FILE.exists() else build_index()
    return _index


# ---------- retrieval ----------

MAX_CHUNKS_PER_DOC = 2  # a slide deck is one doc with many slides; allow 2 so context stays varied
# Raw slides are noisier than the hand-written runbooks/concept notes, so they need a slightly
# better match to win. Without this, 600+ slide chunks crowd out the 13 incident runbooks.
COURSE_WEIGHT = float(os.getenv("COURSE_WEIGHT", "0.85"))
# Exam-style filler: "what is the role of Minikube" is about Minikube, not about (Jenkins/Ansible) roles.
_FILLER = re.compile(r"\b(?:the\s+)?(?:role|purpose|function)\s+of\b", re.I)


def retrieve(question: str, k: int = 3) -> list[dict]:
    index = get_index()
    query_vec = index["vectorizer"].transform([_FILLER.sub(" ", question)])
    # TF-IDF rows are L2-normalised, so the dot product is cosine similarity.
    scores = (index["matrix"] @ query_vec.T).toarray().ravel()
    scores = scores * index["weights"]
    best = scores.argsort()[::-1]
    hits, per_doc = [], {}
    for i in best:
        chunk = index["chunks"][i]
        if per_doc.get(chunk["doc"], 0) >= MAX_CHUNKS_PER_DOC:
            continue
        per_doc[chunk["doc"]] = per_doc.get(chunk["doc"], 0) + 1
        hits.append({**chunk, "score": round(float(scores[i]), 3)})
        if len(hits) == k:
            break
    return hits


def coverage(question: str) -> float:
    """Fraction of the question's (stemmed, non-stop) words that occur anywhere in the docs."""
    words = tokenize(_FILLER.sub(" ", question))
    vocab = get_index()["vectorizer"].vocabulary_
    return sum(w in vocab for w in words) / len(words) if words else 0.0


# ---------- generation ----------

def _call_llm(question: str, hits: list[dict]) -> str:
    context = "\n\n".join(f"[Source: {h['doc']}]\n{h['text']}" for h in hits)
    body = {
        "model": LLM_MODEL,
        "temperature": 0.2,
        "max_tokens": 3000,  # includes the model's hidden reasoning tokens; detailed answers need room
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Excerpts:\n{context}\n\nQuestion: {question}"},
        ],
    }
    if "gpt-oss" in LLM_MODEL and LLM_REASONING_EFFORT:
        body["reasoning_effort"] = LLM_REASONING_EFFORT
    response = httpx.post(
        f"{LLM_BASE_URL.rstrip('/')}/chat/completions",
        headers={"Authorization": f"Bearer {LLM_API_KEY}"},
        json=body,
        timeout=30,
    )
    response.raise_for_status()
    choice = response.json()["choices"][0]
    content = (choice["message"].get("content") or "").strip()
    if not content:  # e.g. the whole token budget went to reasoning
        raise ValueError("LLM returned an empty answer")
    if choice.get("finish_reason") == "length":  # never let a cut-off answer look complete
        content += "\n\n_(Answer cut off because it was too long. Ask about one part at a time.)_"
    return content


def answer(question: str) -> dict:
    hits = retrieve(question)
    top_score = hits[0]["score"] if hits else 0.0
    sources, listed = [], set()
    for h in hits:  # one source line per document
        if h["doc"] not in listed:
            listed.add(h["doc"])
            sources.append({"doc": h["doc"], "title": h["title"], "score": h["score"] , "section": h["text"].splitlines()[0].lstrip("# ").strip()})

    if top_score < MIN_SCORE or coverage(question) < MIN_COVERAGE:
        return {
            "answer": "I don't know: nothing in my runbooks or course notes matches this "
                      "question well enough. Try rephrasing, or add a document for it in docs/.",
            "sources": [],
            "mode": "no_match",
            "top_score": top_score,
        }

    if LLM_API_KEY:
        try:
            reply = _call_llm(question, hits)
            # Second guardrail: word matching can be fooled ("meaning of life" matches "means" in one
            # runbook and "Life Cycle" on a slide); the LLM reads the excerpts and can tell they're unrelated.
            if reply.lower().rstrip(".!").startswith(IDK.lower()):
                return {"answer": "I don't know: the closest runbook and course sections don't answer "
                                  "this question.", "sources": [], "mode": "no_match", "top_score": top_score}
            return {"answer": reply, "sources": sources, "mode": "llm", "top_score": top_score}
        except Exception as exc:  # network/API failure -> still give a useful answer
            fallback_note = f"(LLM unavailable: {type(exc).__name__}) "
    else:
        fallback_note = ""

    # No LLM: a runbook is short, so show all of it. Course slides and concept notes
    # (docs/course/, docs/concepts/) are long, so show only the matching sections.
    top_doc = hits[0]["doc"]
    if "/" in top_doc:
        sections = "\n\n".join(h["text"] for h in hits if h["doc"] == top_doc)
        text = f"Best matching course notes ({top_doc}):\n\n{sections}"
    else:
        runbook = "\n\n".join(c["text"] for c in get_index()["chunks"] if c["doc"] == top_doc)
        text = f"Best matching runbook ({top_doc}):\n\n{runbook}"
    return {
        "answer": f"{fallback_note}{text}",
        "sources": sources,
        "mode": "fallback",
        "top_score": top_score,
    }
