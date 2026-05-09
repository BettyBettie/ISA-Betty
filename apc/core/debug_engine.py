import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from apc.core.system_prompt import load_system_prompt

load_dotenv()

USE_MOCK = True  # switch to False when ready


def analyze_ml_issue(input_data: dict):

    # --- MOCK MODE (SAFE FALLBACK) ---
    if USE_MOCK or not os.getenv("OPENAI_API_KEY"):
        return {
            "likely_root_causes": [
                "Data drift after dataset update",
                "Possible label inconsistency in new data"
            ],
            "confidence": "medium",
            "reasoning": "Mock response (no API used).",
            "debugging_steps": [
                "Check dataset distribution",
                "Validate new labels",
                "Compare pre/post deployment metrics"
            ]
        }

    # --- LOAD SYSTEM PROMPT ---
    system_prompt = load_system_prompt()

    # --- CREATE CLIENT ---
    client = OpenAI()

    # --- BUILD PROMPT ---
    prompt = f"""
{system_prompt}

## Task
Analyze the following ML system issue:

{json.dumps(input_data, indent=2)}

Return ONLY valid JSON.
"""

    # --- CALL MODEL ---
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    # --- EXTRACT TEXT OUTPUT ---
    text_output = response.output[0].content[0].text

    # --- SAFE JSON PARSE ---
    try:
        return json.loads(text_output)
    except json.JSONDecodeError:
        return {
            "error": "Invalid JSON from model",
            "raw_output": text_output
        }