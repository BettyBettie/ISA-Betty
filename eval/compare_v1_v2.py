import json
from versions.v1_prompt_only import ask as ask_v1
from versions.v2_rag import ask as ask_v2
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# -----------------------------
# TEST QUESTIONS (10 required)
# -----------------------------
questions = [
    "What is overfitting?",
    "Explain gradient descent",
    "What is bias variance tradeoff?",
    "What is a loss function?",
    "How do neural networks work?",
    "What is regularization?",
    "Explain supervised learning",
    "What is backpropagation?",
    "What is a learning rate?",
    "Difference between classification and regression"
]

# -----------------------------
# SIMPLE QUALITY SCORING RULES
# (manual review-friendly)
# -----------------------------
def basic_score(answer):
    if not answer:
        return 0
    if "not found" in answer.lower():
        return 1
    if len(answer.split()) < 10:
        return 2
    return 3

# -----------------------------
# RUN EVALUATION
# -----------------------------
results = []

for q in questions:
    print(f"\nQ: {q}")

    a1 = ask_v1(q)
    a2 = ask_v2(q)

    r = {
        "question": q,
        "v1_answer": a1,
        "v2_answer": a2,
        "v1_score": basic_score(a1),
        "v2_score": basic_score(a2),
    }

    results.append(r)

# -----------------------------
# SAVE RESULTS
# -----------------------------
with open("eval/results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\nEvaluation complete. Results saved to eval/results.json")