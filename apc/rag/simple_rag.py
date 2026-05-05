import json
import os


KNOWLEDGE_BASE_PATH = "apc/rag/knowledge_base.json"


def load_kb():
    if not os.path.exists(KNOWLEDGE_BASE_PATH):
        return []
    with open(KNOWLEDGE_BASE_PATH, "r") as f:
        return json.load(f)


def retrieve_context(query: str, top_k: int = 3):
    """
    Simple keyword-based retrieval (MVP RAG).
    Later can upgrade to FAISS / embeddings.
    """
    kb = load_kb()

    scored = []
    for doc in kb:
        score = 0

        text = (doc.get("content", "") + " " + doc.get("title", "")).lower()
        q = query.lower().split()

        for token in q:
            if token in text:
                score += 1

        if score > 0:
            scored.append((score, doc))

    scored.sort(reverse=True, key=lambda x: x[0])

    return [doc for _, doc in scored[:top_k]]