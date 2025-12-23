"""Retry handler with exponential backoff."""

import asyncio
from typing import Awaitable, Callable, TypeVar


T = TypeVar("T")


class RetryHandler:
    """Simple retry helper."""

    def __init__(self, retries: int = 3, backoff: float = 0.5) -> None:
        self.retries = retries
        self.backoff = backoff

    async def run(self, func: Callable[[], Awaitable[T]]) -> T:
        last_exc: Exception | None = None
        for attempt in range(self.retries):
            try:
                return await func()
            except Exception as exc:
                last_exc = exc
                await asyncio.sleep(self.backoff * (2**attempt))
        if last_exc:
            raise last_exc
        raise RuntimeError("Retry failed")

