from typing import Any

from cache import make_cache_key

from app.cache.store import store
from app.config import settings


def lookup(input_data: dict, model_version: str | None = None) -> tuple[str, Any | None]:
    version = model_version or settings.model_version
    key = make_cache_key(input_data, version)
    return key, store.get(key)


def store_result(key: str, result: Any) -> None:
    store.set(key, result)
