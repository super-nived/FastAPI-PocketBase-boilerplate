"""Integration registry for pluggable clients."""

from collections import defaultdict
from typing import Any, Callable


class IntegrationRegistry:
    """Simple registry mapping names to factories."""

    def __init__(self) -> None:
        self._factories: dict[str, Callable[[], Any]] = {}

    def register(self, name: str, factory: Callable[[], Any]) -> None:
        self._factories[name] = factory

    def get(self, name: str) -> Any:
        factory = self._factories.get(name)
        if not factory:
            raise KeyError(f"Integration '{name}' not registered")
        return factory()


registry = IntegrationRegistry()

