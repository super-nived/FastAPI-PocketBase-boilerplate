"""User service contract."""

from abc import ABC, abstractmethod
from typing import Any, Optional


class IUserService(ABC):
    """User management interface."""

    @abstractmethod
    async def get_by_id(self, user_id: str) -> Optional[dict[str, Any]]:
        """Get user by id."""

    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[dict[str, Any]]:
        """Get user by email."""

    @abstractmethod
    async def list_users(self, page: int = 1, page_size: int = 20) -> dict[str, Any]:
        """List users with pagination."""

    @abstractmethod
    async def create_user(self, data: dict[str, Any]) -> dict[str, Any]:
        """Create user."""

    @abstractmethod
    async def update_user(self, user_id: str, data: dict[str, Any]) -> Optional[dict[str, Any]]:
        """Update user."""

    @abstractmethod
    async def delete_user(self, user_id: str) -> bool:
        """Delete user."""

