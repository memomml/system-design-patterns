"""Circuit Breaker & Strategy patterns for resilient distributed systems."""

from __future__ import annotations

from enum import Enum
from typing import Callable, TypeVar

T = TypeVar("T")


class CircuitState(str, Enum):
    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"


class CircuitOpenError(RuntimeError):
    """Raised when a call is rejected because the circuit is open."""


class CircuitBreaker:
    """Simple state-machine Circuit Breaker."""

    def __init__(self, failure_threshold: int = 3) -> None:
        if failure_threshold < 1:
            raise ValueError("failure_threshold must be >= 1")
        self.failure_threshold = failure_threshold
        self.failure_count = 0
        self.state = CircuitState.CLOSED

    def call(self, fn: Callable[[], T]) -> T:
        if self.state == CircuitState.OPEN:
            raise CircuitOpenError("Circuit breaker is OPEN.")
        try:
            result = fn()
        except Exception:
            self.failure_count += 1
            if self.failure_count >= self.failure_threshold:
                self.state = CircuitState.OPEN
            raise
        self.failure_count = 0
        self.state = CircuitState.CLOSED
        return result

    def reset(self) -> None:
        self.failure_count = 0
        self.state = CircuitState.CLOSED
