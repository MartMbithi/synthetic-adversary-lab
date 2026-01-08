
import json

def BuildPrompt(telemetry_path: str) -> str:
    with open(telemetry_path, "r") as f:
        data = json.load(f)

    return f"""
You are an application security engineer.
Analyze the telemetry below and generate a concise, non-repetitive report
with Executive Summary, Key Findings, Risk Assessment, and Recommendations.

TELEMETRY:
{json.dumps(data, indent=2)}
"""
