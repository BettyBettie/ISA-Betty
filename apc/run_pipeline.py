import os
import json
from datetime import datetime

from apc.core.debug_engine import analyze_ml_issue
from apc.evaluation.evaluator import score_output
from apc.visualization.plot_scores import plot_scores_from_results
from apc.reports.generate_report import generate_pdf


TEST_ROOT = "apc/tests"

EVAL_DIR = "apc/artifacts/evaluations"
CHART_DIR = "apc/artifacts/charts"
REPORT_DIR = "apc/artifacts/reports"


def run_pipeline():

    print("\n🚀 ISA Pipeline Starting...\n")

    results = []
    total_score = 0
    max_score = 0

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # -------------------------
    # 1. RUN TEST CASES
    # -------------------------
    for case_folder in sorted(os.listdir(TEST_ROOT)):

        case_path = os.path.join(TEST_ROOT, case_folder)

        if not os.path.isdir(case_path):
            continue

        with open(os.path.join(case_path, "input.json")) as f:
            input_data = json.load(f)

        with open(os.path.join(case_path, "expected.json")) as f:
            expected_data = json.load(f)

        output = analyze_ml_issue(input_data)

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

    # -------------------------
    # 2. SAVE EVALUATION JSON
    # -------------------------
    os.makedirs(EVAL_DIR, exist_ok=True)

    eval_file = os.path.join(EVAL_DIR, f"evaluation_{timestamp}.json")
    latest_file = os.path.join(EVAL_DIR, "latest.json")

    with open(eval_file, "w") as f:
        json.dump(report, f, indent=2)

    with open(latest_file, "w") as f:
        json.dump(report, f, indent=2)

    print("✅ Evaluation saved")

    # -------------------------
    # 3. GENERATE CHART
    # -------------------------
    os.makedirs(CHART_DIR, exist_ok=True)

    chart_file = os.path.join(CHART_DIR, f"score_chart_{timestamp}.png")

    plot_scores_from_results(eval_file, chart_file)

    print("📊 Chart generated")

    # -------------------------
    # 4. GENERATE PDF REPORT
    # -------------------------
    os.makedirs(REPORT_DIR, exist_ok=True)

    pdf_file = os.path.join(REPORT_DIR, f"ISA_Report_{timestamp}.pdf")

    generate_pdf(eval_file, pdf_file)

    print("📄 PDF generated")

    # -------------------------
    # 5. DONE
    # -------------------------
    print("\n🎉 PIPELINE COMPLETE")
    print(f"Final Score: {report['run_metadata']['final_percentage']}%")
    print(f"Report: {pdf_file}")


if __name__ == "__main__":
    run_pipeline()