"""Check the LLM key works, and see real answers. Uses the same code as the app.

    export LLM_API_KEY=gsk_...          # from https://console.groq.com/keys
    python scripts/llm_check.py          # 3 sample questions
    python scripts/llm_check.py --exam   # all 40 exam questions (free tier: ~10 requests/minute, so it paces itself)
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app import rag  # noqa: E402

SAMPLES = [
    "My pod keeps restarting with CrashLoopBackOff",
    "HPA target CPU is 60%, 12 pods are running at 90% CPU. How many pods are needed?",
    "what is the meaning of life",
]


def main() -> None:
    if not rag.LLM_API_KEY:
        sys.exit("LLM_API_KEY is not set. Get a free key at https://console.groq.com/keys, then:\n"
                 "  export LLM_API_KEY=gsk_...")
    print(f"Model: {rag.LLM_MODEL} at {rag.LLM_BASE_URL}\n")
    questions = SAMPLES
    if "--exam" in sys.argv:
        from tests.test_course_questions import EXAM
        questions = [q for q, _ in EXAM]
    for i, q in enumerate(questions, 1):
        start = time.perf_counter()
        result = rag.answer(q)
        print(f"[{i}] Q: {q}\n    mode={result['mode']}  {time.perf_counter() - start:.1f}s  "
              f"sources={[s['doc'] for s in result['sources']]}\n")
        print("    " + result["answer"].replace("\n", "\n    ") + "\n")
        if "LLM unavailable" in result["answer"]:
            print("    !! The LLM call failed: check the key, model name and rate limits.\n")
        if "--exam" in sys.argv and i < len(questions):
            time.sleep(7)  # stay under the free tier's ~10 requests/minute


if __name__ == "__main__":
    main()
