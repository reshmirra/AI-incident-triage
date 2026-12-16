# Alert Triage Summary

This summary was generated before AI analysis.

## Alert Counts

- Total alerts: 120
- P1: 48
- P2: 12
- P3: 38
- P4: 22

## Severity Counts

- critical: 38
- high: 29
- medium: 42
- low: 11

## Most Noisy Services

- postgres-db: 15 alerts
- checkout-service: 14 alerts
- worker-queue: 13 alerts
- notification-service: 12 alerts
- auth-service: 11 alerts
- reporting-service: 11 alerts
- internal-admin: 11 alerts
- marketing-site: 10 alerts
- user-service: 8 alerts
- nginx-ingress: 6 alerts

## Top 20 Risk-Scored Alerts

### P1 | Score: 445 | Database unavailable
- Alert ID: ALERT-0018
- Service: postgres-db
- Team: database
- Environment: production
- Region: eu-west-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: PostgreSQL is unavailable from application nodes

### P1 | Score: 445 | Database unavailable
- Alert ID: ALERT-0031
- Service: postgres-db
- Team: database
- Environment: production
- Region: eu-west-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: PostgreSQL is unavailable from application nodes

### P1 | Score: 445 | Database unavailable
- Alert ID: ALERT-0035
- Service: postgres-db
- Team: database
- Environment: production
- Region: us-east-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: PostgreSQL is unavailable from application nodes

### P1 | Score: 445 | Database unavailable
- Alert ID: ALERT-0044
- Service: postgres-db
- Team: database
- Environment: production
- Region: ap-south-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: PostgreSQL is unavailable from application nodes

### P1 | Score: 445 | Connection pool exhausted
- Alert ID: ALERT-0082
- Service: payment-service
- Team: payments
- Environment: production
- Region: ap-south-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: Database connection pool exhausted

### P1 | Score: 445 | Connection pool exhausted
- Alert ID: ALERT-0115
- Service: auth-service
- Team: platform
- Environment: production
- Region: eu-west-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: Database connection pool exhausted

### P1 | Score: 435 | HTTP 500 spike
- Alert ID: ALERT-0012
- Service: checkout-service
- Team: payments
- Environment: production
- Region: eu-west-1
- Severity: critical
- Customer Impact: True
- Signal Type: errors
- Message: HTTP 500 errors increased above threshold

### P1 | Score: 435 | HTTP 500 spike
- Alert ID: ALERT-0029
- Service: checkout-service
- Team: payments
- Environment: production
- Region: us-east-1
- Severity: critical
- Customer Impact: True
- Signal Type: errors
- Message: HTTP 500 errors increased above threshold

### P1 | Score: 435 | HTTP 500 spike
- Alert ID: ALERT-0052
- Service: checkout-service
- Team: payments
- Environment: production
- Region: us-east-1
- Severity: critical
- Customer Impact: True
- Signal Type: errors
- Message: HTTP 500 errors increased above threshold

### P1 | Score: 435 | HTTP 500 spike
- Alert ID: ALERT-0089
- Service: checkout-service
- Team: payments
- Environment: production
- Region: eu-west-1
- Severity: critical
- Customer Impact: True
- Signal Type: errors
- Message: HTTP 500 errors increased above threshold

### P1 | Score: 435 | Payment failures increasing
- Alert ID: ALERT-0106
- Service: postgres-db
- Team: database
- Environment: production
- Region: us-east-1
- Severity: critical
- Customer Impact: True
- Signal Type: errors
- Message: Payment failure rate above normal baseline

### P1 | Score: 425 | Connection pool exhausted
- Alert ID: ALERT-0054
- Service: redis-cache
- Team: platform
- Environment: production
- Region: ap-south-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: Database connection pool exhausted

### P1 | Score: 425 | Connection pool exhausted
- Alert ID: ALERT-0071
- Service: worker-queue
- Team: backend
- Environment: production
- Region: us-east-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: Database connection pool exhausted

### P1 | Score: 425 | Database unavailable
- Alert ID: ALERT-0096
- Service: worker-queue
- Team: backend
- Environment: production
- Region: eu-west-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: PostgreSQL is unavailable from application nodes

### P1 | Score: 415 | Database unavailable
- Alert ID: ALERT-0007
- Service: postgres-db
- Team: database
- Environment: production
- Region: ap-south-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: PostgreSQL is unavailable from application nodes

### P1 | Score: 415 | Connection pool exhausted
- Alert ID: ALERT-0068
- Service: checkout-service
- Team: payments
- Environment: production
- Region: eu-west-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: Database connection pool exhausted

### P1 | Score: 415 | Database unavailable
- Alert ID: ALERT-0073
- Service: postgres-db
- Team: database
- Environment: production
- Region: us-east-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: PostgreSQL is unavailable from application nodes

### P1 | Score: 415 | Database unavailable
- Alert ID: ALERT-0103
- Service: checkout-service
- Team: payments
- Environment: production
- Region: us-east-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: PostgreSQL is unavailable from application nodes

### P1 | Score: 405 | Payment failures increasing
- Alert ID: ALERT-0010
- Service: payment-service
- Team: payments
- Environment: production
- Region: ap-south-1
- Severity: critical
- Customer Impact: True
- Signal Type: errors
- Message: Payment failure rate above normal baseline

### P1 | Score: 405 | Database unavailable
- Alert ID: ALERT-0023
- Service: notification-service
- Team: backend
- Environment: production
- Region: eu-west-1
- Severity: critical
- Customer Impact: True
- Signal Type: availability
- Message: PostgreSQL is unavailable from application nodes


## Services With Highest Alert Volume

- postgres-db: 15 alerts, max risk score 445
- checkout-service: 14 alerts, max risk score 435
- worker-queue: 13 alerts, max risk score 425
- notification-service: 12 alerts, max risk score 405
- auth-service: 11 alerts, max risk score 445
- reporting-service: 11 alerts, max risk score 350
- internal-admin: 11 alerts, max risk score 300
- marketing-site: 10 alerts, max risk score 380
- user-service: 8 alerts, max risk score 395
- nginx-ingress: 6 alerts, max risk score 365
