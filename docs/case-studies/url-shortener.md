# Case Study: URL Shortener

## Requirements

Create short links, redirect quickly, allow owners to disable links, and collect basic aggregate analytics. Clarify whether custom aliases, expiration, and abuse reporting are in scope.

## API

- POST /v1/links — create a link with an optional idempotency key
- GET /{code} — redirect to the destination
- DELETE /v1/links/{id} — disable an owned link
- GET /v1/links/{id}/stats — return aggregate counters

## Data model

- links: id, code, destination_url, owner_id, created_at, expires_at, disabled_at
- click_events: id, link_id, occurred_at, coarse_region

Add a unique index on code and indexes for owner_id and expiration processing. Validate destination schemes and apply abuse controls.

## Read path

1. Resolve code from a cache.
2. On cache miss, read the database and populate cache with a bounded TTL.
3. Check disabled and expiration state.
4. Redirect using an explicit policy for permanent versus temporary redirects.

## Write path

Generate a collision-resistant code, insert it under a unique constraint, and retry only on a code collision. Enforce ownership and idempotency at the API boundary.

## Scaling and trade-offs

- Cache-aside improves hot redirect latency but requires invalidation when links are disabled.
- A relational database is a straightforward source of truth.
- Analytics should be asynchronous so click tracking does not dominate redirect latency.
- Approximate counters reduce write amplification but change reporting accuracy.

## Failure modes and security

Define behavior when cache or analytics is unavailable. Rate-limit creation, detect malicious destinations, avoid open redirect abuse, and do not expose private owner data in public analytics.
