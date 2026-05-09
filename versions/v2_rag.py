from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from openai import OpenAI
import json

client = OpenAI()

# -----------------------------
# LOAD VECTOR STORE (FIXED PATH)
# -----------------------------
embeddings = OpenAIEmbeddings()

vectorstore = FAISS.load_local(
    "/Users/mirror/Documents/Projects/APC/rag/vector_store",
    embeddings,
    allow_dangerous_deserialization=True
)

# -----------------------------
# RETRIEVAL
# -----------------------------
def retrieve_context(question, k=5):
    docs = vectorstore.similarity_search(question, k=k)

    if not docs:
        return "No relevant context found."

    return "\n\n".join([d.page_content for d in docs])

# -----------------------------
# PROMPT
# -----------------------------
def build_prompt(question, context):
    return f"""
You are ISA (Intelligent Study Assistant).

You MUST use the provided context if relevant.

Context:
{context}

Question:
{question}

Answer clearly and concisely.
"""

# -----------------------------
# GENERATE ANSWER
# -----------------------------
def ask(question):
    context = retrieve_context(question)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": build_prompt(question, context)}
        ]
    )

    return response.choices[0].message.content

# -----------------------------
# RUN + SAVE
# -----------------------------
if __name__ == "__main__":

    questions = [
        "What is overfitting?",
        "Explain gradient descent",
        "What is bias variance tradeoff?",
        "What is a loss function?",
        "How do neural networks work?"
    ]

    results = []

    for q in questions:
        results.append({
            "question": q,
            "v2_answer": ask(q)
        })

    with open("eval/v2_results.json", "w") as f:
        json.dump(results, f, indent=2)

    print("V2 saved successfully → eval/v2_results.json")