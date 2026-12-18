"""OpsMind API: serves the web page and answers questions."""
import json
import os
import socket
import sys
import time
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from app import rag

APP_VERSION = os.getenv("APP_VERSION", "dev")
POD_NAME = os.getenv("POD_NAME", socket.gethostname())
INDEX_HTML = (Path(__file__).parent / "static" / "index.html").read_text(encoding="utf-8")


def log_event(action: str, **fields) -> None:
    """One JSON object per line on stdout -> Filebeat -> Logstash -> Elasticsearch."""
    record = {
        "@timestamp": datetime.now(timezone.utc).isoformat(),
        "service": "opsmind",
        "action": action,
        "version": APP_VERSION,
        "pod": POD_NAME,
        **fields,
    }
    print(json.dumps(record), file=sys.stdout, flush=True)


class AskRequest(BaseModel):
    # Long enough for a pasted multiple-choice question with its options and instructions.
    question: str = Field(..., min_length=3, max_length=4000)


class Source(BaseModel):
    doc: str
    title: str
    score: float
    section: str = ""


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]
    mode: str
    latency_ms: int
    version: str
    pod: str


@asynccontextmanager
async def lifespan(_: FastAPI):
    index = rag.get_index()  # load the index once, before serving traffic
    log_event("startup", chunks=len(index["chunks"]), llm_enabled=bool(rag.LLM_API_KEY))
    yield


app = FastAPI(title="OpsMind", version=APP_VERSION, lifespan=lifespan)


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return INDEX_HTML


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/info")
def info() -> dict:
    index = rag.get_index()
    return {
        "version": APP_VERSION,
        "pod": POD_NAME,
        "runbooks": len({c["doc"] for c in index["chunks"] if "/" not in c["doc"]}),
        "course_docs": len({c["doc"] for c in index["chunks"] if "/" in c["doc"]}),  # slides + concept notes
        "chunks": len(index["chunks"]),
        "llm_enabled": bool(rag.LLM_API_KEY),
    }


@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest) -> AskResponse:
    start = time.perf_counter()
    result = rag.answer(req.question.strip())
    latency_ms = int((time.perf_counter() - start) * 1000)
    sources = result["sources"]
    log_event(
        "ask",
        question=req.question.strip(),
        top_doc=sources[0]["doc"] if sources else None,
        score=result["top_score"],
        mode=result["mode"],
        low_confidence=result["mode"] == "no_match",
        latency_ms=latency_ms,
    )
    return AskResponse(
        answer=result["answer"], sources=sources, mode=result["mode"],
        latency_ms=latency_ms, version=APP_VERSION, pod=POD_NAME,
    )

class FeedbackRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=4000)
    helpful: bool
    top_doc: str | None = None


@app.post("/feedback")
def feedback(req: FeedbackRequest) -> dict:
    log_event("feedback", question=req.question.strip(), helpful=req.helpful, top_doc=req.top_doc)
    return {"ok": True}