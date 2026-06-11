#!/usr/bin/env bash
set -e

echo "Running AI Incident Triage Assistant demo..."

python generate_alerts.py
python risk_scoring.py
python ai_triage.py
python incident_report.py

echo ""
echo "Demo complete."
echo "Reports generated in ./reports"
