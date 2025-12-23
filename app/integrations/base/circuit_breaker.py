"""Simple circuit breaker."""

import time


class CircuitBreaker:
    """Minimal circuit breaker implementation."""

    def __init__(self, failure_threshold: int = 5, reset_timeout: int = 30) -> None:
        self.failure_threshold = failure_threshold
        self.reset_timeout = reset_timeout
        self.failure_count = 0
        self.last_failure_time: float | None = None

    def allow_request(self) -> bool:
        if self.last_failure_time is None:
            return True
        if self.failure_count < self.failure_threshold:
            return True
        if time.time() - self.last_failure_time > self.reset_timeout:
            self.reset()
            return True
        return False

    def record_success(self) -> None:
        self.reset()

    def record_failure(self) -> None:
        self.failure_count += 1
        self.last_failure_time = time.time()

    def reset(self) -> None:
        self.failure_count = 0
        self.last_failure_time = None

