import streamlit as st
import json
import os
import matplotlib.pyplot as plt

st.title("ISA - AI Production Copilot Dashboard")

# -----------------------------
# Load latest evaluation file
# -----------------------------
eval_dir = "apc/artifacts/evaluations"

files = sorted(os.listdir(eval_dir), reverse=True)

latest_file = os.path.join(eval_dir, files[0])

with open(latest_file) as f:
    data = json.load(f)

st.subheader("Run Summary")

st.write(data["run_metadata"])

# -----------------------------
# Show scores
# -----------------------------
scores = [r["score"]["percentage"] for r in data["results"]]
tests = [r["test_case"] for r in data["results"]]

fig, ax = plt.subplots()
ax.bar(tests, scores)
ax.set_ylabel("Score %")
ax.set_xlabel("Test Cases")
ax.set_title("Evaluation Results")

st.pyplot(fig)

# -----------------------------
# Expand details
# -----------------------------
st.subheader("Detailed Results")

for r in data["results"]:
    with st.expander(r["test_case"]):
        st.json(r)