from contextlib import asynccontextmanager
from fastapi import FastAPI
from redis.asyncio import Redis
from app.settings.config import settings
from app.src.database.connection import redis_wrapper
from app.settings.logger import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Подключение к Redis...")
    redis_wrapper.client = Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        db=settings.redis_db,
        decode_responses=True,
    )
    yield
    # Shutdown
    logger.info("Закрытие соединения с Redis...")
    if redis_wrapper.client:
        await redis_wrapper.client.aclose()
