"""A small token-bucket rate limiter simulation."""

from dataclasses import dataclass
from time import monotonic


@dataclass
class TokenBucket:
    capacity: float
    refill_rate: float
    tokens: float | None = None
    updated_at: float | None = None

    def __post_init__(self) -> None:
        if self.capacity <= 0 or self.refill_rate <= 0:
            raise ValueError("capacity and refill_rate must be positive")
        if self.tokens is None:
            self.tokens = self.capacity
        if not 0 <= self.tokens <= self.capacity:
            raise ValueError("tokens must be between zero and capacity")
        if self.updated_at is None:
            self.updated_at = monotonic()

    def allow(self, cost: float = 1.0, now: float | None = None) -> bool:
        if cost <= 0 or cost > self.capacity:
            raise ValueError("cost must be positive and no greater than capacity")
        current = monotonic() if now is None else now
        assert self.updated_at is not None and self.tokens is not None
        elapsed = max(0.0, current - self.updated_at)
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_rate)
        self.updated_at = max(self.updated_at, current)
        if self.tokens < cost:
            return False
        self.tokens -= cost
        return True
