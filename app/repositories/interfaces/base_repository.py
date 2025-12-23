"""Base repository contract."""

from abc import ABC, abstractmethod
from typing import Any, Optional


class IBaseRepository(ABC):
    """Generic CRUD repository interface."""

    @abstractmethod
    async def find_by_id(self, id: str) -> Optional[dict[str, Any]]:
        """Find record by ID."""

    @abstractmethod
    async def find_all(self, skip: int = 0, limit: int = 100) -> dict[str, Any]:
        """List records with pagination."""

    @abstractmethod
    async def create(self, data: dict[str, Any]) -> dict[str, Any]:
        """Create record."""

    @abstractmethod
    async def update(self, id: str, data: dict[str, Any]) -> Optional[dict[str, Any]]:
        """Update record."""

    @abstractmethod
    async def delete(self, id: str) -> bool:
        """Delete record."""

