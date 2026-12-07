# System Design Playbook

A practical collection of system design fundamentals, trade-offs, reference architectures, and runnable simulations.

## Learning path

1. Requirements: functional scope, SLOs, capacity estimates
2. Foundations: HTTP, DNS, load balancing, databases, caching
3. Distributed systems: replication, partitioning, consistency
4. Async processing: queues, retries, idempotency, outbox/inbox
5. Reliability: timeouts, bulkheads, circuit breakers, graceful degradation
6. Security and observability
7. End-to-end case studies

## Implemented case studies

- [URL shortener](docs/case-studies/url-shortener.md)
- [Notification platform](docs/case-studies/notification-platform.md)
- [E-commerce order processing](docs/case-studies/order-processing.md)

## Runnable simulations

The token-bucket rate limiter in simulations/token_bucket.py has deterministic tests.

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
```

## Engineering principles

Explain why a design is appropriate; do not present one architecture as universally correct. Quantify assumptions and document consistency, availability, latency, and cost trade-offs.

## Repository layout

- docs/fundamentals/ — core concepts
- docs/case-studies/ — end-to-end designs
- simulations/ — small runnable experiments
- templates/ — reusable design checklists

## License

MIT
