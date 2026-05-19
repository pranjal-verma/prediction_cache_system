from typing import Any


class InMemoryCacheStore:
    """In-memory store for dev; swap for Redis later."""

    def __init__(self) -> None:
        self._data: dict[str, Any] = {}

    def get(self, key: str) -> Any | None:
        return self._data.get(key)

    def set(self, key: str, value: Any) -> None:
        self._data[key] = value


store = InMemoryCacheStore()
