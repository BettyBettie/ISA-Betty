import os
from dotenv import load_dotenv
from openai import OpenAI
from apc.rag.simple_rag import retrieve_context
from apc.core.system_prompt import load_system_prompt

load_dotenv()

USE_MOCK = True  # keep consistent with your project


def answer_with_rag(query: str):
    """
    RAG + LLM:
    1. retrieve context
    2. generate grounded answer
    """

    # --- retrieve context ---
    context = retrieve_context(query)

    # --- mock mode ---
    if USE_MOCK or not os.getenv("OPENAI_API_KEY"):
        return {
            "mode": "rag_llm",
            "query": query,
            "context": context,
            "answer": "Mock answer based on retrieved context.",
            "note": "LLM not used (mock mode)"
        }

    # --- load system prompt ---
    system_prompt = load_system_prompt()

    # --- build context string ---
    context_text = "\n".join([
        f"{c['title']}: {c['content']}"
        for c in context
    ])

    # --- create client ---
    client = OpenAI()

    # --- build prompt ---
    prompt = f"""
{system_prompt}

## Context
{context_text}

## Question
{query}

## Instructions
Answer using ONLY the provided context.
If context is insufficient, say you are unsure.
Be concise and factual.
"""

    # --- call model ---
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    text_output = response.output[0].content[0].text

    return {
        "mode": "rag_llm",
        "query": query,
        "context": context,
        "answer": text_output
    }