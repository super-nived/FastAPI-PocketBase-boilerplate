"""PocketBase HTTP client."""

import logging
from typing import Any, Optional

import httpx

from app.core.exceptions import UnauthorizedError


logger = logging.getLogger(__name__)


class PocketBaseClient:
    """Async PocketBase client."""

    def __init__(self, base_url: str, admin_email: str, admin_password: str) -> None:
        self._base_url = base_url.rstrip("/")
        self._admin_email = admin_email
        self._admin_password = admin_password
        self._client: Optional[httpx.AsyncClient] = None
        self._token: Optional[str] = None

    async def __aenter__(self) -> "PocketBaseClient":
        self._client = httpx.AsyncClient(base_url=self._base_url, timeout=10.0)
        await self.authenticate_admin()
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        if self._client:
            await self._client.aclose()
        self._client = None

    async def authenticate_admin(self) -> None:
        """Authenticate admin and store token."""
        if not self._client:
            raise RuntimeError("Client not initialized")

        response = await self._client.post(
            "/api/admins/auth-with-password",
            json={"identity": self._admin_email, "password": self._admin_password},
        )
        response.raise_for_status()
        data = response.json()
        self._token = data.get("token")
        logger.info("Authenticated with PocketBase admin account")

    def _headers(self) -> dict[str, str]:
        if not self._token:
            raise UnauthorizedError("PocketBase token missing")
        return {"Authorization": self._token}

    async def get_records(
        self,
        collection: str,
        page: int = 1,
        per_page: int = 20,
        filter_query: Optional[str] = None,
    ) -> dict[str, Any]:
        """Fetch list of records."""
        params = {"page": page, "perPage": per_page}
        if filter_query:
            params["filter"] = filter_query

        resp = await self._client.get(
            f"/api/collections/{collection}/records",
            params=params,
            headers=self._headers(),
        )
        resp.raise_for_status()
        return resp.json()

    async def get_first_record(self, collection: str, filter_query: str) -> Optional[dict[str, Any]]:
        """Fetch first record matching filter."""
        records = await self.get_records(collection, page=1, per_page=1, filter_query=filter_query)
        items = records.get("items") or []
        return items[0] if items else None

    async def get_record(self, collection: str, record_id: str) -> Optional[dict[str, Any]]:
        """Fetch record by id."""
        resp = await self._client.get(
            f"/api/collections/{collection}/records/{record_id}",
            headers=self._headers(),
        )
        if resp.status_code == 404:
            return None
        resp.raise_for_status()
        return resp.json()

    async def create_record(self, collection: str, data: dict[str, Any]) -> dict[str, Any]:
        """Create new record."""
        resp = await self._client.post(
            f"/api/collections/{collection}/records",
            json=data,
            headers=self._headers(),
        )
        resp.raise_for_status()
        return resp.json()

    async def update_record(self, collection: str, record_id: str, data: dict[str, Any]) -> Optional[dict[str, Any]]:
        """Update record."""
        resp = await self._client.patch(
            f"/api/collections/{collection}/records/{record_id}",
            json=data,
            headers=self._headers(),
        )
        if resp.status_code == 404:
            return None
        resp.raise_for_status()
        return resp.json()

    async def delete_record(self, collection: str, record_id: str) -> bool:
        """Delete record."""
        resp = await self._client.delete(
            f"/api/collections/{collection}/records/{record_id}",
            headers=self._headers(),
        )
        if resp.status_code == 404:
            return False
        resp.raise_for_status()
        return True

