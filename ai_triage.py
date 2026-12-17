import shutil
import subprocess
from pathlib import Path

SUMMARY_FILE = Path("reports/alert_summary.md")
AI_REPORT_FILE = Path("reports/ai_triage_report.md")


def build_prompt(summary: str) -> str:
    return f"""
You are a senior Incident Commander and Site Reliability Engineer.

You are reviewing a summarized and risk-scored alert report.

Important rules:
- Do not assume facts that are not present.
- Do not invent services.
- Use the risk scores as input, but do not blindly trust them.
- Identify which alerts are likely root-cause candidates.
- Identify which alerts are likely symptoms.
- Keep humans in control.
- Be concise and practical.

Return the answer in this exact structure:

# AI Incident Triage Report

## 1. Executive Summary

## 2. Recommended Incident Priority
Choose one: P1, P2, P3, P4

## 3. Top Incidents To Investigate First
For each incident include:
- Priority
- Service
- Why it matters
- Evidence
- Customer impact
- Recommended owner/team

## 4. Likely Root Cause Candidates

## 5. Likely Symptoms / Secondary Alerts

## 6. Immediate Next Commands Or Checks

## 7. Escalation Recommendation

## 8. Human Validation Checklist

## 9. Confidence Score

Alert Summary:

{summary}
"""


# def ask_ollama(prompt: str) -> str:
#   result = subprocess.run(
#      ["ollama", "run", "mistral"],
#       input=prompt,
#       text=True,
#       capture_output=True,
#       check=True,
#   )
 #   return result.stdout """

def ask_ollama(prompt: str) -> str:
    if shutil.which("ollama") is None:
        return "Ollama is not installed. Install it from https://ollama.com and run: ollama pull mistral\n"

    result = subprocess.run(
        ["ollama", "run", "mistral"],
        input=prompt,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        return f"Ollama returned an error:\n{result.stderr}\nTry: ollama pull mistral\n"
    return result.stdout

def main() -> None:
    if not SUMMARY_FILE.exists():
        raise FileNotFoundError("reports/alert_summary.md not found. Run risk_scoring.py first.")

    summary = SUMMARY_FILE.read_text(encoding="utf-8")
    prompt = build_prompt(summary)

    print("Sending summarized alerts to local AI model...")
    response = ask_ollama(prompt)

    AI_REPORT_FILE.write_text(response, encoding="utf-8")

    print(f"AI triage report written to {AI_REPORT_FILE}")
    print("\n--- AI TRIAGE RESPONSE ---\n")
    print(response)


if __name__ == "__main__":
    main()
