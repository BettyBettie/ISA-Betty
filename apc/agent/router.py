from apc.rag.simple_rag import retrieve_context
from apc.core.debug_engine import analyze_ml_issue


def route_query(query: str, input_data: dict = None):
    """
    Decides which tool to use:
    - RAG for knowledge questions
    - Debug engine for ML failures
    """

    query_lower = query.lower()

    # ------------------------
    # 1. ML debugging route
    # ------------------------
    if input_data is not None:
        return {
            "mode": "debug_engine",
            "result": analyze_ml_issue(input_data)
        }

    # ------------------------
    # 2. RAG route
    # ------------------------
    if "what" in query_lower or "explain" in query_lower or "why" in query_lower:
        context = retrieve_context(query)

        return {
            "mode": "rag",
            "context": context,
            "answer": "Retrieved knowledge-based context"
        }

    # ------------------------
    # 3. fallback
    # ------------------------
    return {
        "mode": "general_llm",
        "answer": "Use LLM here (optional future upgrade)"
    }