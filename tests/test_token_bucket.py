import pytest

from simulations.token_bucket import TokenBucket


def test_bucket_allows_burst_then_rejects():
    bucket = TokenBucket(capacity=2, refill_rate=1, updated_at=10)
    assert bucket.allow(now=10)
    assert bucket.allow(now=10)
    assert not bucket.allow(now=10)


def test_bucket_refills_over_time():
    bucket = TokenBucket(capacity=2, refill_rate=1, updated_at=10)
    assert bucket.allow(now=10)
    assert bucket.allow(now=10)
    assert bucket.allow(now=11)
    assert not bucket.allow(now=11)


def test_invalid_cost_is_rejected():
    bucket = TokenBucket(capacity=2, refill_rate=1, updated_at=0)
    with pytest.raises(ValueError):
        bucket.allow(cost=3, now=0)
