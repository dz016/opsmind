"""Build the search index from docs/. Runs during `docker build`."""
from app.rag import DOCS_DIR, INDEX_FILE, build_index, save_index

if __name__ == "__main__":
    index = build_index()
    save_index(index)
    docs = {c["doc"] for c in index["chunks"]}
    print(f"Indexed {len(index['chunks'])} chunks from {len(docs)} documents in {DOCS_DIR} -> {INDEX_FILE}")
