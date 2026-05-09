from openai import OpenAI
from dotenv import load_dotenv
from datetime import datetime
import os

# -------------------------
# Load ENV
# -------------------------
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# -------------------------
# Test Cases
# -------------------------
TEST_CASES = [
    {
        "id": "t1",
        "query": "Why does my RAG return irrelevant results even when embedding similarity is high?"
    },
    {
        "id": "t2",
        "query": "How do I reduce hallucinations in an LLM chatbot using retrieval?"
    }
]

# -------------------------
# Real LLM Call
# -------------------------
def llm_call(prompt):

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content

# -------------------------
# A - Bare Prompt
# -------------------------
def run_bare(query):
    return llm_call(query)

# -------------------------
# System Layer
# -------------------------
def system_layer(query):

    return {
        "intent": "debug",
        "entities": ["RAG", "LLM", "retrieval"],
        "query": query
    }

# -------------------------
# Task Layer
# -------------------------
def task_layer(system_output):

    return {
        "task_type": "debug",
        "retrieval_queries": [
            system_output["query"]
        ]
    }

# -------------------------
# Retrieval Layer (mocked)
# -------------------------
def retrieval_layer(task):

    return [
        "Vector similarity does not guarantee relevance",
        "Chunking strategy affects retrieval quality",
        "Cross-encoder rerankers improve precision",
        "Hybrid search reduces semantic drift"
    ]

# -------------------------
# Context Builder
# -------------------------
def build_context(system_output, task, retrieved):

    retrieved_text = "\n".join(
        [f"- {r}" for r in retrieved]
    )

    return f"""
You are an AI debugging assistant.

System Intent:
{system_output['intent']}

Task Type:
{task['task_type']}

Retrieved Knowledge:
{retrieved_text}

User Query:
{system_output['query']}

Provide:
1. Root cause analysis
2. Debugging steps
3. Architecture recommendations
"""

# -------------------------
# B - Full Pipeline
# -------------------------
def run_full(query):

    system_output = system_layer(query)

    task = task_layer(system_output)

    retrieved = retrieval_layer(task)

    context = build_context(
        system_output,
        task,
        retrieved
    )

    return llm_call(context)

# -------------------------
# Run A/B Test
# -------------------------
def run_ab_test():

    results = []

    for case in TEST_CASES:

        query = case["query"]

        print(f"\nRunning test: {case['id']}")

        bare_output = run_bare(query)

        full_output = run_full(query)

        results.append({
            "id": case["id"],
            "query": query,
            "bare": bare_output,
            "full": full_output
        })

    return results

# -------------------------
# Print Results
# -------------------------
if __name__ == "__main__":

    results = run_ab_test()

    print("\n===== REAL A/B TEST RESULTS =====\n")

    for r in results:

        print(f"ID: {r['id']}")
        print(f"QUERY: {r['query']}\n")

        print("🅰️ BARE PROMPT OUTPUT:\n")
        print(r["bare"])

        print("\n")
        print("=" * 80)
        print("\n")

        print("🅱️ FULL CONTEXT OUTPUT:\n")
        print(r["full"])

        print("\n")
        print("-" * 80)
        print("\n")