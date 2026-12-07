# System Design Playbook

A practical, evidence-driven collection of system design fundamentals, trade-offs, reference architectures, and small runnable simulations.

## Learning path

1. Requirements: functional scope, SLOs, capacity estimates
2. Foundations: HTTP, DNS, load balancing, databases, caching
3. Distributed systems: replication, partitioning, consistency
4. Async processing: queues, retries, idempotency, outbox/inbox
5. Reliability: timeouts, bulkheads, circuit breakers, graceful degradation
6. Security and observability
7. End-to-end case studies

## Case studies

- URL shortener
- Notification platform
- E-commerce order processing
- Multi-tenant SaaS
- Feed and timeline service

Each design should include requirements, estimates, API/data model, architecture, bottlenecks, failure modes, security, observability, and alternatives.

## Engineering principles

Explain why a design is appropriate; do not present one architecture as universally correct. Quantify assumptions and document consistency, availability, latency, and cost trade-offs.

## Repository layout

```
docs/fundamentals/   core concepts
docs/case-studies/   end-to-end designs
simulations/         small runnable experiments
templates/           reusable design checklists
```

## License

MIT
