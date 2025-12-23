"""Authentication service contract."""

from abc import ABC, abstractmethod
from typing import Any


class IAuthService(ABC):
    """Auth service interface."""

    @abstractmethod
    async def login(self, email: str, password: str) -> dict[str, Any]:
        """Authenticate user and return tokens."""

    @abstractmethod
    async def refresh(self, refresh_token: str) -> dict[str, str]:
        """Refresh tokens."""

