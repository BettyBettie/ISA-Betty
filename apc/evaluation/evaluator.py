def score_output(input_data: dict, output: dict, expected: dict = None):

    score = 0
    max_score = 5

    # 1. structure check
    required = ["likely_root_causes", "confidence", "reasoning", "debugging_steps"]
    if all(k in output for k in required):
        score += 1

    # 2. expected comparison (simple overlap logic)
    if expected:
        if set(output.get("likely_root_causes", [])) & set(expected.get("likely_root_causes", [])):
            score += 2

        if output.get("confidence") == expected.get("confidence"):
            score += 1

    # 3. reasoning quality
    if len(output.get("reasoning", "")) > 40:
        score += 1

    return {
        "score": score,
        "max_score": max_score,
        "percentage": round(score / max_score * 100, 2)
    }