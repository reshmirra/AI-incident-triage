import json
from collections import Counter, defaultdict
from pathlib import Path

INPUT_FILE = Path("alerts/alerts.json")
REPORT_DIR = Path("reports")
SCORED_FILE = REPORT_DIR / "scored_alerts.json"
SUMMARY_FILE = REPORT_DIR / "alert_summary.md"

SEVERITY_SCORE = {
    "critical": 100,
    "high": 75,
    "medium": 40,
    "low": 15,
}

CRITICALITY_SCORE = {
    "critical": 60,
    "high": 40,
    "medium": 20,
    "low": 5,
}

SIGNAL_SCORE = {
    "availability": 80,
    "errors": 70,
    "latency": 50,
    "backlog": 45,
    "stability": 40,
    "capacity": 25,
    "performance": 20,
    "maintenance": 5,
}


def calculate_risk_score(alert: dict) -> int:
    score = 0

    score += SEVERITY_SCORE.get(alert["severity"], 0)
    score += CRITICALITY_SCORE.get(alert["service_criticality"], 0)
    score += SIGNAL_SCORE.get(alert["signal_type"], 0)

    if alert["environment"] == "production":
        score += 75

    if alert["customer_impact"]:
        score += 100

    if alert["status"] == "firing":
        score += 30

    return score


def priority_from_score(score: int) -> str:
    if score >= 320:
        return "P1"
    if score >= 240:
        return "P2"
    if score >= 150:
        return "P3"
    return "P4"


def load_alerts() -> list[dict]:
    if not INPUT_FILE.exists():
        raise FileNotFoundError("alerts/alerts.json not found. Run generate_alerts.py first.")

    return json.loads(INPUT_FILE.read_text(encoding="utf-8"))


def score_alerts(alerts: list[dict]) -> list[dict]:
    scored = []

    for alert in alerts:
        score = calculate_risk_score(alert)
        alert_with_score = {
            **alert,
            "risk_score": score,
            "recommended_priority": priority_from_score(score),
        }
        scored.append(alert_with_score)

    return sorted(scored, key=lambda item: item["risk_score"], reverse=True)


def write_summary(scored_alerts: list[dict]) -> None:
    REPORT_DIR.mkdir(exist_ok=True)

    top_alerts = scored_alerts[:20]
    priority_counts = Counter(alert["recommended_priority"] for alert in scored_alerts)
    service_counts = Counter(alert["service"] for alert in scored_alerts)
    severity_counts = Counter(alert["severity"] for alert in scored_alerts)

    grouped_by_service = defaultdict(list)
    for alert in scored_alerts:
        grouped_by_service[alert["service"]].append(alert)

    with open(SUMMARY_FILE, "w", encoding="utf-8") as report:
        report.write("# Alert Triage Summary\n\n")
        report.write("This summary was generated before AI analysis.\n\n")

        report.write("## Alert Counts\n\n")
        report.write(f"- Total alerts: {len(scored_alerts)}\n")
        for priority, count in priority_counts.items():
            report.write(f"- {priority}: {count}\n")

        report.write("\n## Severity Counts\n\n")
        for severity, count in severity_counts.items():
            report.write(f"- {severity}: {count}\n")

        report.write("\n## Most Noisy Services\n\n")
        for service, count in service_counts.most_common(10):
            report.write(f"- {service}: {count} alerts\n")

        report.write("\n## Top 20 Risk-Scored Alerts\n\n")
        for alert in top_alerts:
            report.write(f"### {alert['recommended_priority']} | Score: {alert['risk_score']} | {alert['name']}\n")
            report.write(f"- Alert ID: {alert['alert_id']}\n")
            report.write(f"- Service: {alert['service']}\n")
            report.write(f"- Team: {alert['team']}\n")
            report.write(f"- Environment: {alert['environment']}\n")
            report.write(f"- Region: {alert['region']}\n")
            report.write(f"- Severity: {alert['severity']}\n")
            report.write(f"- Customer Impact: {alert['customer_impact']}\n")
            report.write(f"- Signal Type: {alert['signal_type']}\n")
            report.write(f"- Message: {alert['message']}\n\n")

        report.write("\n## Services With Highest Alert Volume\n\n")
        for service, alerts in sorted(grouped_by_service.items(), key=lambda item: len(item[1]), reverse=True)[:10]:
            max_score = max(alert["risk_score"] for alert in alerts)
            report.write(f"- {service}: {len(alerts)} alerts, max risk score {max_score}\n")


def main() -> None:
    alerts = load_alerts()
    scored_alerts = score_alerts(alerts)

    REPORT_DIR.mkdir(exist_ok=True)
    SCORED_FILE.write_text(json.dumps(scored_alerts, indent=2), encoding="utf-8")
    write_summary(scored_alerts)

    print(f"Scored {len(scored_alerts)} alerts")
    print(f"Saved scored alerts to {SCORED_FILE}")
    print(f"Saved summary to {SUMMARY_FILE}")
    print("\nTop 5 alerts:\n")

    for alert in scored_alerts[:5]:
        print(
            f"{alert['recommended_priority']} | score={alert['risk_score']} | "
            f"{alert['service']} | {alert['name']} | customer_impact={alert['customer_impact']}"
        )


if __name__ == "__main__":
    main()
