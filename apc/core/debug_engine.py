import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

USE_MOCK = True


def analyze_ml_issue(input_data: dict):

    issue = input_data.get("observed_issue", "").lower()
    metrics = input_data.get("metrics", {})
    metrics_str = str(metrics).lower()

    # =========================
    # MOCK MODE (IMPROVED REALISM)
    # =========================
    if USE_MOCK or not os.getenv("OPENAI_API_KEY"):

        # -------------------------
        # CASE 1: IMAGE / ACCURACY / DRIFT
        # -------------------------
        if "accuracy" in issue or "data drift" in metrics_str:
            return {
                "likely_root_causes": [
                    "Data distribution shift after retraining",
                    "Label inconsistency in newly added dataset"
                ],
                "confidence": "high",
                "reasoning": "Accuracy drop strongly correlates with dataset change and drift signals.",
                "debugging_steps": [
                    "Compare training vs production data distribution",
                    "Inspect new dataset labeling quality",
                    "Run drift detection analysis"
                ]
            }

        # -------------------------
        # CASE 2: CTR / RECOMMENDER
        # -------------------------
        if "ctr" in issue or "user_age" in metrics_str:
            return {
                "likely_root_causes": [
                    "Feature pipeline regression (missing user features)",
                    "ETL pipeline inconsistency after deployment"
                ],
                "confidence": "medium",
                "reasoning": "CTR drop aligns with missing feature warning in logs.",
                "debugging_steps": [
                    "Validate feature completeness in ETL",
                    "Check missing user features (e.g. age)",
                    "Compare pre/post pipeline outputs"
                ]
            }

        # -------------------------
        # CASE 3: FRAUD / CLASSIFICATION IMBALANCE
        # -------------------------
        if "false positives" in issue or "precision" in metrics_str:
            return {
                "likely_root_causes": [
                    "Decision threshold miscalibration after model upgrade",
                    "Class imbalance not handled properly"
                ],
                "confidence": "medium",
                "reasoning": "Increase in false positives suggests precision degradation.",
                "debugging_steps": [
                    "Review classification threshold",
                    "Check class distribution changes",
                    "Re-evaluate precision/recall tradeoff"
                ]
            }

        # -------------------------
        # CASE 4: LATENCY / PERFORMANCE
        # -------------------------
        if "latency" in issue:
            return {
                "likely_root_causes": [
                    "Inference bottleneck under increased traffic",
                    "CPU saturation due to scaling limits"
                ],
                "confidence": "high",
                "reasoning": "Latency spike indicates infrastructure scaling issue.",
                "debugging_steps": [
                    "Monitor CPU and memory usage",
                    "Profile inference pipeline",
                    "Check autoscaling configuration"
                ]
            }

        # -------------------------
        # CASE 5: DEFAULT / UNKNOWN
        # -------------------------
        return {
            "likely_root_causes": [
                "Unknown system degradation pattern",
                "Insufficient monitoring signals"
            ],
            "confidence": "low",
            "reasoning": "No strong pattern detected in logs or metrics.",
            "debugging_steps": [
                "Increase logging granularity",
                "Check recent deployments",
                "Run anomaly detection on metrics"
            ]
        }

    # =========================
    # REAL API MODE (unchanged)
    # =========================
    client = OpenAI()

    prompt = f"""
Analyze this ML issue and return ONLY JSON:

{json.dumps(input_data, indent=2)}
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    text_output = response.output[0].content[0].text

    return json.loads(text_output)