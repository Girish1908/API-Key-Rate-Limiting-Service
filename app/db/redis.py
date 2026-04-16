import redis.asyncio as redis
from app.core.config import settings

# Global redis client
redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)

async def check_redis_connection():
    # just ping to verify
    await redis_client.ping()

async def get_redis():
    return redis_client
