import asyncio
from collections.abc import Sequence
from typing import Any

from arq.connections import ArqRedis, RedisSettings, create_pool

from src.app.core.config import get_settings

_pool: ArqRedis | None = None
_lock = asyncio.Lock()


def redis_settings() -> RedisSettings:
    settings = get_settings()
    return RedisSettings.from_dsn(settings.redis_url)


async def get_arq_pool() -> ArqRedis:
    global _pool
    if _pool is not None:
        return _pool

    async with _lock:
        if _pool is None:
            _pool = await create_pool(redis_settings())

    return _pool


async def close_arq_pool() -> None:
    global _pool
    if _pool is None:
        return
    await _pool.close()
    _pool = None


async def enqueue_job(function_name: str, *args: Sequence[Any] | Any, **kwargs: Any):
    pool = await get_arq_pool()
    return await pool.enqueue_job(function_name, *args, **kwargs)
