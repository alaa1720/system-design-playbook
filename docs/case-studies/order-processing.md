# Case Study: E-Commerce Order Processing

## Requirements

Accept orders reliably, reserve inventory, collect payment through an external provider, and communicate order status. The system must handle duplicate requests and ambiguous provider outcomes.

## Suggested workflow

1. API validates cart and customer authorization.
2. One database transaction creates the order in Pending state and an outbox event.
3. An orchestrator or workflow worker requests inventory reservation.
4. Payment is authorized with a stable provider idempotency key.
5. The order advances to Confirmed only after required steps succeed.
6. Failures trigger compensating actions, such as releasing inventory or voiding authorization.

## State machine

Pending → InventoryReserved → PaymentAuthorized → Confirmed

Failure paths should be explicit: InventoryRejected, PaymentFailed, CompensationPending, Cancelled. Avoid silently jumping between states.

## Data consistency

Use a transactional outbox for publishing state changes and an inbox or idempotency table for consuming them. Each state transition should be conditional and transactional. External side effects cannot be rolled back by a database transaction; use compensating actions.

## Operational concerns

Track age of orders in each state, stuck workflows, payment ambiguity, inventory reservation expiry, retry counts, and compensation failures. Provide operator tooling to inspect and safely resume workflows.

## Key trade-offs

Compare orchestration with choreography. Orchestration makes process state and recovery more visible; choreography reduces central coordination but can make cross-service behavior harder to reason about.
