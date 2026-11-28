import pytest
from patterns.circuit_breaker import CircuitBreaker, CircuitOpenError, CircuitState


def test_circuit_breaker_opens_after_threshold():
    cb = CircuitBreaker(failure_threshold=2)

    def fail():
        raise ConnectionError("timeout")

    with pytest.raises(ConnectionError):
        cb.call(fail)
    assert cb.state == CircuitState.CLOSED

    with pytest.raises(ConnectionError):
        cb.call(fail)
    assert cb.state == CircuitState.OPEN

    with pytest.raises(CircuitOpenError):
        cb.call(lambda: "ok")

    cb.reset()
    assert cb.call(lambda: "recovered") == "recovered"
