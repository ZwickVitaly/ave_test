from redis.asyncio import Redis
from app.settings.config import settings
from typing import Optional


class RedisWrapper:
    client: Optional[Redis] = None


redis_wrapper = RedisWrapper()


async def get_redis() -> Redis:
    if redis_wrapper.client is None:
        raise RuntimeError("Redis client not initialized")
    return redis_wrapper.client
