MODEL_VERSION = "v1_mock"

import json
import os
from datetime import datetime

from apc.core.debug_engine import analyze_ml_issue
from apc.evaluation.evaluator import score_output
from apc.visualization.plot_scores import plot_scores

test_root = "apc/tests"

results = []
total_score = 0
max_score = 0

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# -----------------------------
# Iterate structured dataset
# -----------------------------
for case_folder in sorted(os.listdir(test_root)):

    case_path = os.path.join(test_root, case_folder)

    if not os.path.isdir(case_path):
        continue

    input_path = os.path.join(case_path, "input.json")
    expected_path = os.path.join(case_path, "expected.json")

    # Load input
    with open(input_path) as f:
        input_data = json.load(f)

    # Load expected
    with open(expected_path) as f:
        expected_data = json.load(f)

    # Run model
    output = analyze_ml_issue(input_data)

    # Evaluate
    score = score_output(input_data, output, expected_data)

    total_score += score["score"]
    max_score += score["max_score"]

    results.append({
        "test_case": case_folder,
        "input": input_data,
        "output": output,
        "expected": expected_data,
        "score": score
    })

# -----------------------------
# Final report
# -----------------------------
report = {
    "run_metadata": {
        "timestamp": timestamp,
        "total_cases": len(results),
        "total_score": total_score,
        "max_score": max_score,
        "final_percentage": round(total_score / max_score * 100, 2)
    },
    "results": results
}

# -----------------------------
# Save results
# -----------------------------
output_dir = "apc/artifacts/evaluations"
os.makedirs(output_dir, exist_ok=True)

output_file = os.path.join(
    output_dir,
    f"evaluation_results_{timestamp}.json"
)

with open(output_file, "w") as f:
    json.dump(report, f, indent=2)

print("\nSaved:", output_file)
print("Final Score:", report["run_metadata"]["final_percentage"])
chart_path = f"apc/artifacts/charts/score_chart_{timestamp}.png"

plot_scores(output_file, chart_path)