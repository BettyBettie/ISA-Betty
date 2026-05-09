from openai import OpenAI
import json

client = OpenAI()

def ask(question):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"Answer clearly: {question}"
        }]
    )
    return response.choices[0].message.content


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
            "v1_answer": ask(q)
        })

    with open("eval/v1_results.json", "w") as f:
        json.dump(results, f, indent=2)

    print("V1 saved")