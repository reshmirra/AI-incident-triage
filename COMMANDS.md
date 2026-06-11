# Commands For Video Recording

Run these commands in order.

## 1. Show project structure

```bash
tree
```

## 2. Generate fake production alerts

```bash
python3 generate_alerts.py
```

## 3. Show alert count and raw alert file

```bash
cat alerts/alerts.json | head -40
```

Optional if jq is installed:

```bash
jq length alerts/alerts.json
jq '.[0]' alerts/alerts.json
```

## 4. Run risk scoring

```bash
python3 risk_scoring.py
```

## 5. Show alert summary

```bash
cat reports/alert_summary.md
```

## 6. Open risk scoring code

```bash
code risk_scoring.py
```

## 7. Confirm local model

```bash
ollama list
```

## 8. Run AI triage

```bash
python3 ai_triage.py
```

## 9. Open AI triage code

```bash
code ai_triage.py
```

## 10. Show AI report

```bash
cat reports/ai_triage_report.md
```

## 11. Generate final incident report

```bash
python3 incident_report.py
```

## 12. Show final report

```bash
cat reports/final_incident_report.md
```

## 13. Human validation checks

```bash
grep -i "postgres-db" reports/alert_summary.md | head
grep -i "checkout-service" reports/alert_summary.md | head
grep -i "customer impact" reports/alert_summary.md | head
```

## 14. Optional full demo

```bash
bash run_demo.sh
```
