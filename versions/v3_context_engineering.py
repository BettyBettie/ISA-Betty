from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from openai import OpenAI
import json

client = OpenAI()

# -----------------------------
# LOAD VECTOR STORE
# -----------------------------
embeddings = OpenAIEmbeddings()

vectorstore = FAISS.load_local(
    "/Users/mirror/Documents/Projects/APC/rag/vector_store",
    embeddings,
    allow_dangerous_deserialization=True
)

# -----------------------------
# MEMORY
# -----------------------------
conversation_summary = ""

# -----------------------------
# SYSTEM PROMPT
# -----------------------------
SYSTEM_PROMPT = """
You are ISA (Intelligent Study Assistant).

Rules:
- Use context when available
- Be concise and accurate
- Prefer grounded answers
"""

# -----------------------------
# ROUTING (dynamic RAG budget)
# -----------------------------
def should_use_rag(question):
    q = question.lower()

    simple_keywords = ["what is", "define", "meaning"]
    if any(k in q for k in simple_keywords):
        return True

    if len(question.split()) < 8:
        return False

    return True


# -----------------------------
# RETRIEVAL
# -----------------------------
def retrieve_context(question, k=3):
    docs = vectorstore.similarity_search(question, k=k)
    return "\n\n".join([d.page_content for d in docs])


# -----------------------------
# PROMPT BUILDER
# -----------------------------
def build_prompt(question, context):
    return f"""
{SYSTEM_PROMPT}

Conversation Summary:
{conversation_summary[-500:]}

Context:
{context}

Question:
{question}

Answer:
"""


# -----------------------------
# GENERATE ANSWER
# -----------------------------
def generate_answer(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


# -----------------------------
# FAITHFULNESS (0–1)
# -----------------------------
def faithfulness_score(context, answer):
    if not context:
        return 0.3

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"""
Score faithfulness (0-1).

Context:
{context}

Answer:
{answer}

Return ONLY number.
"""
        }]
    )
    try:
        return float(response.choices[0].message.content.strip())
    except:
        return 0.5


# -----------------------------
# RELEVANCY (0–1)
# -----------------------------
def relevancy_score(question, answer):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"""
Score relevancy (0-1).

Question:
{question}

Answer:
{answer}

Return ONLY number.
"""
        }]
    )
    try:
        return float(response.choices[0].message.content.strip())
    except:
        return 0.5


# -----------------------------
# MEMORY UPDATE
# -----------------------------
def update_memory(question, answer):
    global conversation_summary
    conversation_summary += f"\nQ: {question}\nA: {answer}\n"


# -----------------------------
# MAIN FUNCTION
# -----------------------------
def ask(question):

    use_rag = should_use_rag(question)

    context = ""
    if use_rag:
        context = retrieve_context(question, k=3)

    prompt = build_prompt(question, context)

    answer = generate_answer(prompt)

    # metrics
    faith = faithfulness_score(context, answer)
    rel = relevancy_score(question, answer)

    update_memory(question, answer)

    print("\n--- V3 METRICS ---")
    print("Faithfulness:", faith)
    print("Relevancy:", rel)

    return answer, faith, rel


# -----------------------------
# RUN + SAVE RESULTS (IMPORTANT)
# -----------------------------
if __name__ == "__main__":

    questions = [
        "What is overfitting?",
        "Explain gradient descent",
        "What is bias variance tradeoff?",
        "Compare classification vs regression",
        "Why do neural networks need activation functions?"
    ]

    results = []

    for q in questions:
        answer, faith, rel = ask(q)

        results.append({
            "question": q,
            "v3_answer": answer,
            "faithfulness": faith,
            "relevancy": rel
        })

with open("eval/v3_results.json", "w") as f:
    json.dump(results, f, indent=2)

    print("\nV3 evaluation saved to eval/v3_results.json")