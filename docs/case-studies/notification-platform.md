# Case Study: Notification Platform

## Requirements
Users can request email, SMS, or push notifications. Requests must be accepted quickly, delivery is asynchronous, and duplicate delivery should be minimized. Delivery is at-least-once at the queue boundary; providers may still have ambiguous outcomes.

## High-level design
1. API authenticates the caller, validates the request, and stores a notification plus outbox record in one database transaction.
2. An outbox dispatcher publishes a durable event.
3. Channel-specific workers consume events and call provider adapters.
4. Attempts and provider responses are persisted for audit and troubleshooting.
5. Failed transient attempts are retried with bounded exponential backoff; exhausted or invalid messages are dead-lettered.

## Data model
- notifications: id, tenant_id, channel, recipient_ref, template_id, payload, status, created_at
- outbox_messages: id, aggregate_id, event_type, payload, published_at
- delivery_attempts: id, notification_id, attempt_number, status, provider_reference, error_code, attempted_at

Avoid storing secrets or unnecessary sensitive recipient data in event payloads. Prefer references to protected records.

## Reliability decisions
- Idempotency key prevents duplicate API submissions.
- Worker deduplication prevents repeated business processing.
- Provider idempotency keys should be used when supported.
- A timeout after provider submission is ambiguous; retry policy must account for possible duplicate delivery.
- Per-tenant quotas and queue isolation reduce noisy-neighbor impact.

## Observability
Track accepted rate, queue age, delivery success rate by channel/provider, retry rate, dead-letter count, and provider latency. Alert on sustained queue age and sudden delivery degradation.

## Open trade-offs
Compare a shared queue with channel-specific queues, and decide whether ordering is required per user or per notification.
