"""HTTP client with simple resilience helpers."""

import asyncio
from typing import Any, Optional

import httpx

from app.integrations.base.circuit_breaker import CircuitBreaker
from app.integrations.base.rate_limiter import RateLimiter
from app.integrations.base.retry_handler import RetryHandler


class BaseExternalClient:
    """Reusable HTTP client for integrations."""

    def __init__(
        self,
        base_url: str,
        timeout: float = 10.0,
        breaker: Optional[CircuitBreaker] = None,
        rate_limiter: Optional[RateLimiter] = None,
        retry_handler: Optional[RetryHandler] = None,
    ) -> None:
        self._client = httpx.AsyncClient(base_url=base_url, timeout=timeout)
        self._breaker = breaker or CircuitBreaker()
        self._rate_limiter = rate_limiter or RateLimiter()
        self._retry_handler = retry_handler or RetryHandler()

    async def _request(self, method: str, path: str, **kwargs) -> httpx.Response:
        await self._rate_limiter.acquire()

        async def do_request() -> httpx.Response:
            return await self._client.request(method, path, **kwargs)

        if not self._breaker.allow_request():
            self._rate_limiter.release()
            raise RuntimeError("Circuit open")

        try:
            response = await self._retry_handler.run(do_request)
            self._breaker.record_success()
            response.raise_for_status()
            return response
        except Exception as exc:
            self._breaker.record_failure()
            raise exc
        finally:
            self._rate_limiter.release()

    async def get(self, path: str, params: Optional[dict[str, Any]] = None) -> Any:
        resp = await self._request("GET", path, params=params)
        return resp.json()

    async def post(self, path: str, json: Optional[dict[str, Any]] = None) -> Any:
        resp = await self._request("POST", path, json=json)
        return resp.json()

    async def close(self) -> None:
        await self._client.aclose()
