"""PocketBase user repository."""

from typing import Any, Optional

from app.repositories.interfaces.user_repository import IUserRepository
from app.repositories.pocketbase.base_repository import PocketBaseRepository


class PocketBaseUserRepository(PocketBaseRepository, IUserRepository):
    """User repository using PocketBase collection."""

    def __init__(self, client, collection: str = "users") -> None:
        super().__init__(client, collection=collection)

    async def find_by_email(self, email: str) -> Optional[dict[str, Any]]:
        filter_query = f'email = "{email}"'
        return await self._client.get_first_record(self._collection, filter_query)

    async def find_by_id(self, id: str) -> Optional[dict[str, Any]]:
        user = await super().find_by_id(id)
        if user:
            user.pop("password", None)
        return user

    async def create(self, data: dict[str, Any]) -> dict[str, Any]:
        created = await super().create(data)
        created.pop("password", None)
        return created

    async def update(self, id: str, data: dict[str, Any]) -> Optional[dict[str, Any]]:
        updated = await super().update(id, data)
        if updated:
            updated.pop("password", None)
        return updated
