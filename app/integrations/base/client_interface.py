"""External client contract."""

from abc import ABC, abstractmethod
from typing import Any, Optional


class IExternalClient(ABC):
    """Interface for external API clients."""

    @abstractmethod
    async def get(self, path: str, params: Optional[dict[str, Any]] = None) -> Any:
        """Perform GET request."""

    @abstractmethod
    async def post(self, path: str, data: Optional[dict[str, Any]] = None) -> Any:
        """Perform POST request."""

