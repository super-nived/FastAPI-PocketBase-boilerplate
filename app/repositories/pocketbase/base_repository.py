"""PocketBase generic repository implementation."""

from typing import Any, Optional

from app.repositories.interfaces.base_repository import IBaseRepository
from app.repositories.pocketbase.client import PocketBaseClient


class PocketBaseRepository(IBaseRepository):
    """Generic CRUD implementation for PocketBase collections."""

    def __init__(self, client: PocketBaseClient, collection: str) -> None:
        self._client = client
        self._collection = collection

    async def find_by_id(self, id: str) -> Optional[dict[str, Any]]:
        return await self._client.get_record(self._collection, id)

    async def find_all(self, skip: int = 0, limit: int = 100) -> dict[str, Any]:
        page = (skip // limit) + 1 if limit else 1
        records = await self._client.get_records(
            self._collection,
            page=page,
            per_page=limit,
        )
        return {"items": records.get("items", []), "total": records.get("totalItems", 0)}

    async def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return await self._client.create_record(self._collection, data)

    async def update(self, id: str, data: dict[str, Any]) -> Optional[dict[str, Any]]:
        return await self._client.update_record(self._collection, id, data)

    async def delete(self, id: str) -> bool:
        return await self._client.delete_record(self._collection, id)

