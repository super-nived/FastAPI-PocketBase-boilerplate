"""Naive rate limiter using asyncio semaphore."""

import asyncio


class RateLimiter:
    """Limit concurrent outbound calls."""

    def __init__(self, max_concurrent: int = 5) -> None:
        self._sem = asyncio.Semaphore(max_concurrent)

    async def acquire(self):
        await self._sem.acquire()

    def release(self):
        self._sem.release()

