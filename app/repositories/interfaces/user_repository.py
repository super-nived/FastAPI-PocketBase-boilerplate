"""User repository contract."""

from abc import ABC, abstractmethod
from typing import Any, Optional

from app.repositories.interfaces.base_repository import IBaseRepository


class IUserRepository(IBaseRepository, ABC):
    """User specific operations."""

    @abstractmethod
    async def find_by_email(self, email: str) -> Optional[dict[str, Any]]:
        """Find user by email."""
