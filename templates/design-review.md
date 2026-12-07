# System Design Review Template

## 1. Problem and scope
- Users and primary use cases:
- In-scope / out-of-scope:
- Constraints and assumptions:

## 2. Requirements
### Functional
### Non-functional
- Availability target:
- Latency target (p50/p95/p99):
- Durability and consistency:
- Security / privacy:
- Cost constraints:

## 3. Capacity estimates
Show assumptions and units for daily active users, average and peak requests per second, read/write ratio, data growth, retention, and bandwidth.

## 4. API and data model
Document representative requests, responses, indexes, and ownership boundaries.

## 5. Architecture
Describe components and request/event flows. Include a diagram and explain each boundary.

## 6. Bottlenecks and trade-offs
Compare at least two viable options. Explain why the selected option fits the stated constraints.

## 7. Failure modes
Cover dependency timeouts, partial failures, retries, duplicate delivery, overload, and recovery.

## 8. Security and observability
Threat model, authentication/authorization, secrets, logs, metrics, traces, and alerts.

## 9. Evolution plan
Explain what should change when traffic, team size, or product requirements grow.
