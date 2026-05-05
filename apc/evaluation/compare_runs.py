import json

def compare(file1, file2):

    with open(file1) as f:
        a = json.load(f)

    with open(file2) as f:
        b = json.load(f)

    print("Run A:", a["run_metadata"]["final_percentage"])
    print("Run B:", b["run_metadata"]["final_percentage"])

    diff = b["run_metadata"]["final_percentage"] - a["run_metadata"]["final_percentage"]

    print("Improvement:", diff, "%")


if __name__ == "__main__":
    compare(
        "apc/artifacts/evaluations/run_a.json",
        "apc/artifacts/evaluations/run_b.json"
    )