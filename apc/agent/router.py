from apc.rag.rag_llm import answer_with_rag
from apc.core.debug_engine import analyze_ml_issue
from apc.core.system_prompt import load_system_prompt


def route_query(query: str, input_data: dict = None):
    """
    Unified Agent Router:
    - routes between RAG + LLM
    - ML debugging engine
    - fallback handling
    """

    system_prompt = load_system_prompt()
    query_lower = query.lower()

    print(f"[ROUTER] Query received: {query}")

    # ------------------------
    # 1. ML DEBUGGING MODE
    # ------------------------
    if input_data is not None:
        print("[ROUTER] Mode: DEBUG_ENGINE")

        return {
            "mode": "debug_engine",
            "system_prompt_used": True,
            "result": analyze_ml_issue(input_data)
        }

    # ------------------------
    # 2. RAG + LLM MODE
    # ------------------------
    if any(keyword in query_lower for keyword in ["what", "why", "how", "explain"]):
        print("[ROUTER] Mode: RAG_LLM")

        return answer_with_rag(query)

    # ------------------------
    # 3. FALLBACK MODE
    # ------------------------
    print("[ROUTER] Mode: FALLBACK")

    return {
        "mode": "fallback",
        "system_prompt_used": True,
        "query": query,
        "answer": "No matching route found. Extend agent capabilities."
    }