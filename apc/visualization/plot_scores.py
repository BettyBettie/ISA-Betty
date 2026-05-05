import json
import os
import matplotlib.pyplot as plt


def plot_scores_from_results(results_file, output_file):

    with open(results_file) as f:
        data = json.load(f)

    results = data["results"]

    scores = [r["score"]["percentage"] for r in results]
    tests = [r["test_case"] for r in results]

    plt.figure()

    plt.bar(tests, scores)

    plt.title("ISA Evaluation Scores")
    plt.xlabel("Test Cases")
    plt.ylabel("Score %")

    plt.xticks(rotation=45)
    plt.tight_layout()

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    plt.savefig(output_file)
    plt.close()

    print(f"Chart saved: {output_file}")