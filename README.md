# AI Incident Triage Assistant

This project demonstrates how DevOps/SRE teams can use AI to prioritize production alerts safely and practically.

## Goal

When production systems generate many alerts, engineers need to know:

- What should be investigated first?
- Which alerts are symptoms?
- Which alerts indicate customer impact?
- What should be escalated?
- What should only be monitored?

This demo builds a local AI Incident Triage Assistant.

## Workflow

Alerts
→ Risk Scoring Engine
→ Alert Summary
→ Local AI Triage
→ Incident Report
→ Human Validation

## Requirements

- Python 3.10+
- Ollama installed locally
- Mistral model available locally

Install / run Mistral:

```bash
ollama run mistral
```

## Run the Demo

```bash
python generate_alerts.py
python risk_scoring.py
python ai_triage.py
python incident_report.py
```

Or run everything:

```bash
bash run_demo.sh
```

## Files

- `generate_alerts.py` - Creates 120 realistic production alerts.
- `risk_scoring.py` - Scores alerts using severity, customer impact, environment, and service criticality.
- `ai_triage.py` - Sends summarized alerts to local Mistral using Ollama.
- `incident_report.py` - Creates a final markdown report.
- `alerts/alerts.json` - Raw generated alerts.
- `reports/scored_alerts.json` - Alerts with risk scores.
- `reports/alert_summary.md` - Human-readable summarized alert data.
- `reports/ai_triage_report.md` - AI-generated triage report.
- `reports/final_incident_report.md` - Final report with human validation checklist.

## Important

AI should not automatically declare incidents or execute remediation without human approval.

This project is intentionally human-in-the-loop.

## Connect With Me
- **Watch this video** : https://youtu.be/uCfRCH0kdoY
- **YouTube**: [Subscribe to @learnwithdevopsengineer](https://www.youtube.com/@learnwithdevopsengineer)
- **Project Video**: [Watch the AI Incident Triage Assistant demo](https://youtu.be/uCfRCH0kdoY)
- **Newsletter**: [Subscribe to LearnWithDevOpsEngineer](https://learnwithdevopsengineer.beehiiv.com/)
- **Topmate Sessions**:
  - [Kubernetes Incident Handling](https://topmate.io/learnwithdevopsengineer/2039398)
  - [1:1 Session](https://topmate.io/learnwithdevopsengineer/2039323)
  - [CI/CD Pipeline Simulation Pack](https://topmate.io/learnwithdevopsengineer/2054727)
