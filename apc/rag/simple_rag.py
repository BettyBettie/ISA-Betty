import json
import os
import numpy as np
from sentence_transformers import SentenceTransformer

KNOWLEDGE_BASE_PATH = "apc/rag/knowledge_base.json"

model = SentenceTransformer("all-MiniLM-L6-v2")


def load_kb():
    if not os.path.exists(KNOWLEDGE_BASE_PATH):
        return []
    with open(KNOWLEDGE_BASE_PATH, "r") as f:
        return json.load(f)


def build_embeddings(kb):
    texts = [
        doc["title"] + " " + doc["content"]
        for doc in kb
    ]
    embeddings = model.encode(texts)
    return texts, embeddings


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def retrieve_context(query: str, top_k: int = 3, threshold: float = 0.25):
    """
    Improved RAG:
    - semantic search
    - filtering weak matches
    - structured output
    """

    kb = load_kb()
    if not kb:
        return []

    texts, kb_embeddings = build_embeddings(kb)
    query_embedding = model.encode([query])[0]

    results = []

    for idx, emb in enumerate(kb_embeddings):
        score = cosine_similarity(query_embedding, emb)

        if score >= threshold:
            results.append({
                "title": kb[idx]["title"],
                "content": kb[idx]["content"],
                "score": round(float(score), 3),
                "reason": "Semantic similarity match between query and knowledge base"
            })

    # sort best first
    results.sort(key=lambda x: x["score"], reverse=True)

    return results[:top_k]