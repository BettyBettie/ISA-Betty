import json

# -----------------------------
# LOAD ALL 3 VERSIONS
# -----------------------------
with open("eval/v1_results.json", "r") as f:
    v1 = json.load(f)

with open("eval/v2_results.json", "r") as f:
    v2 = json.load(f)

with open("eval/v3_results.json", "r") as f:
    v3 = json.load(f)

# -----------------------------
# HEURISTIC SCORE (V1/V2)
# -----------------------------
def heuristic(ans):
    if not ans:
        return 0
    if "not found" in ans.lower():
        return 1
    if len(ans.split()) < 8:
        return 1.5
    if len(ans.split()) > 20:
        return 3
    return 2

# -----------------------------
# SCORES
# -----------------------------
v1_scores = [heuristic(d["v1_answer"]) for d in v1]
v2_scores = [heuristic(d["v2_answer"]) for d in v2]

v3_scores = [
    ((d["faithfulness"] + d["relevancy"]) / 2) * 3
    for d in v3
]

# -----------------------------
# AVG
# -----------------------------
def avg(x):
    return sum(x) / len(x)

print("\n=== FINAL CLEAN COMPARISON ===")

print("V1 Avg Score:", round(avg(v1_scores), 2))
print("V2 Avg Score:", round(avg(v2_scores), 2))
print("V3 Avg Score:", round(avg(v3_scores), 2))

print("\nImprovements:")
print("V1 → V2:", round(avg(v2_scores) - avg(v1_scores), 2))
print("V2 → V3:", round(avg(v3_scores) - avg(v2_scores), 2))