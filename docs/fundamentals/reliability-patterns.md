# Reliability Patterns

## Timeouts
Every network boundary should have an explicit deadline. A caller's deadline should bound downstream work; avoid allowing retries to exceed the request budget.

## Retries and backoff
Retry only failures that are plausibly transient. Use bounded attempts, exponential backoff, jitter, and a retry budget. Do not retry non-idempotent operations unless they have an idempotency strategy.

## Idempotency
A repeated command should not create repeated business effects. Persist an idempotency key or message identifier with the result in the same transaction as the business change.

## Circuit breakers
Stop sending requests to a dependency that is persistently failing. Define closed, open, and half-open behavior, including how probes are admitted.

## Bulkheads
Isolate resource pools so saturation in one workload does not consume every thread, connection, or worker.

## Queue-based load leveling
Queues absorb bursts but do not create infinite capacity. Define queue age/length alerts, consumer concurrency, poison-message handling, retention, and a dead-letter process.

## Graceful degradation
Identify which capabilities can be disabled or served with stale/cached data when dependencies fail. Make degraded behavior explicit to callers and operators.
