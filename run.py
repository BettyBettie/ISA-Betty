import json
from apc.core.debug_engine import analyze_ml_issue
from apc.evaluation.evaluator import score_output

# -----------------------------
# Load ONE test case
# -----------------------------
with open("apc/tests/test_case_1/input.json") as f:
    input_data = json.load(f)

with open("apc/tests/test_case_1/expected.json") as f:
    expected_data = json.load(f)

# -----------------------------
# Run model
# -----------------------------
output = analyze_ml_issue(input_data)

# -----------------------------
# Evaluate
# -----------------------------
score = score_output(input_data, output, expected_data)

# -----------------------------
# Print result
# -----------------------------
result = {
    "input": input_data,
    "output": output,
    "expected": expected_data,
    "score": score
}

print(json.dumps(result, indent=2))