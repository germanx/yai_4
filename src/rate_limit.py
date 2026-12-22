from functools import lru_cache

from slowapi import Limiter
from slowapi.util import get_remote_address

from src.settings import get_settings


@lru_cache
def get_limiter() -> Limiter:
    return Limiter(key_func=get_remote_address)


def get_chat_rate_limit() -> str:
    return get_settings().chat_rate_limit
