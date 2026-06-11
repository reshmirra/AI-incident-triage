import json
import random
from datetime import datetime, timedelta
from pathlib import Path

OUTPUT_DIR = Path("alerts")
OUTPUT_FILE = OUTPUT_DIR / "alerts.json"

SERVICES = [
    {"name": "postgres-db", "criticality": "critical", "team": "database"},
    {"name": "auth-service", "criticality": "critical", "team": "platform"},
    {"name": "checkout-service", "criticality": "critical", "team": "payments"},
    {"name": "payment-service", "criticality": "critical", "team": "payments"},
    {"name": "user-service", "criticality": "high", "team": "backend"},
    {"name": "notification-service", "criticality": "medium", "team": "backend"},
    {"name": "reporting-service", "criticality": "medium", "team": "data"},
    {"name": "marketing-site", "criticality": "low", "team": "frontend"},
    {"name": "internal-admin", "criticality": "medium", "team": "platform"},
    {"name": "redis-cache", "criticality": "high", "team": "platform"},
    {"name": "nginx-ingress", "criticality": "high", "team": "platform"},
    {"name": "worker-queue", "criticality": "high", "team": "backend"},
]

ALERT_TEMPLATES = [
    {
        "name": "Database unavailable",
        "severity": "critical",
        "message": "PostgreSQL is unavailable from application nodes",
        "customer_impact": True,
        "signal_type": "availability",
    },
    {
        "name": "Connection pool exhausted",
        "severity": "critical",
        "message": "Database connection pool exhausted",
        "customer_impact": True,
        "signal_type": "availability",
    },
    {
        "name": "HTTP 500 spike",
        "severity": "critical",
        "message": "HTTP 500 errors increased above threshold",
        "customer_impact": True,
        "signal_type": "errors",
    },
    {
        "name": "Checkout latency high",
        "severity": "high",
        "message": "Checkout latency p95 above 3 seconds",
        "customer_impact": True,
        "signal_type": "latency",
    },
    {
        "name": "Payment failures increasing",
        "severity": "critical",
        "message": "Payment failure rate above normal baseline",
        "customer_impact": True,
        "signal_type": "errors",
    },
    {
        "name": "Pod restart loop",
        "severity": "high",
        "message": "Kubernetes pod restarting repeatedly",
        "customer_impact": False,
        "signal_type": "stability",
    },
    {
        "name": "CPU usage high",
        "severity": "medium",
        "message": "CPU usage above 85 percent",
        "customer_impact": False,
        "signal_type": "capacity",
    },
    {
        "name": "Memory usage high",
        "severity": "medium",
        "message": "Memory usage above 90 percent",
        "customer_impact": False,
        "signal_type": "capacity",
    },
    {
        "name": "Disk usage warning",
        "severity": "medium",
        "message": "Disk usage above 75 percent",
        "customer_impact": False,
        "signal_type": "capacity",
    },
    {
        "name": "SSL certificate expiring",
        "severity": "low",
        "message": "SSL certificate expires in 14 days",
        "customer_impact": False,
        "signal_type": "maintenance",
    },
    {
        "name": "Queue depth increasing",
        "severity": "high",
        "message": "Message queue depth increasing rapidly",
        "customer_impact": True,
        "signal_type": "backlog",
    },
    {
        "name": "Cache miss rate high",
        "severity": "medium",
        "message": "Redis cache miss rate above threshold",
        "customer_impact": False,
        "signal_type": "performance",
    },
]

ENVIRONMENTS = ["production", "staging", "dev"]
REGIONS = ["eu-west-1", "us-east-1", "ap-south-1"]


def weighted_environment() -> str:
    return random.choices(ENVIRONMENTS, weights=[70, 20, 10], k=1)[0]


def generate_alert(alert_id: int, timestamp: datetime) -> dict:
    service = random.choice(SERVICES)
    template = random.choice(ALERT_TEMPLATES)
    environment = weighted_environment()

    # Make a few alerts very important so the triage has a clear P1 storyline.
    if alert_id in [7, 18, 31, 44, 73]:
        service = {"name": "postgres-db", "criticality": "critical", "team": "database"}
        template = {
            "name": "Database unavailable",
            "severity": "critical",
            "message": "PostgreSQL is unavailable from application nodes",
            "customer_impact": True,
            "signal_type": "availability",
        }
        environment = "production"

    if alert_id in [12, 29, 52, 89]:
        service = {"name": "checkout-service", "criticality": "critical", "team": "payments"}
        template = {
            "name": "HTTP 500 spike",
            "severity": "critical",
            "message": "HTTP 500 errors increased above threshold",
            "customer_impact": True,
            "signal_type": "errors",
        }
        environment = "production"

    return {
        "alert_id": f"ALERT-{alert_id:04d}",
        "timestamp": timestamp.isoformat(),
        "service": service["name"],
        "team": service["team"],
        "service_criticality": service["criticality"],
        "environment": environment,
        "region": random.choice(REGIONS),
        "severity": template["severity"],
        "name": template["name"],
        "message": template["message"],
        "customer_impact": template["customer_impact"],
        "signal_type": template["signal_type"],
        "status": random.choice(["firing", "firing", "firing", "resolved"]),
    }


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)

    now = datetime.now()
    alerts = []

    for i in range(1, 121):
        timestamp = now - timedelta(minutes=random.randint(1, 90))
        alerts.append(generate_alert(i, timestamp))

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(alerts, file, indent=2)

    print(f"Generated {len(alerts)} alerts in {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
