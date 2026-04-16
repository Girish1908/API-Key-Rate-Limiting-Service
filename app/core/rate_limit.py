import time
from fastapi import HTTPException, status
from app.db.redis import get_redis
from app.core.config import settings
import math

class RateLimiter:
    def __init__(self, requests_per_minute: int = None):
        if requests_per_minute is None:
             self.requests_per_minute = settings.RATE_LIMIT_PER_MINUTE
        else:
             self.requests_per_minute = requests_per_minute
        self.window = 60 # seconds

    async def check_rate_limit(self, api_key: str) -> dict:
        redis = await get_redis()
        current_minute = math.floor(time.time() / self.window)
        # using current minute to segment keys
        redis_key = f"rate_limit:{api_key}:{current_minute}"

        # We can use a pipeline to ensure atomic increment and expire
        async with redis.pipeline() as pipe:
            try:
                pipe.incr(redis_key)
                pipe.ttl(redis_key)
                results = await pipe.execute()
                
                request_count = results[0]
                ttl = results[1]

                if request_count == 1:
                    # new key
                    await redis.expire(redis_key, self.window)
                    ttl = self.window
                
                # fallback
                if ttl < 0:
                     await redis.expire(redis_key, self.window)
                     ttl = self.window

            except Exception as e:
                # if redis fails just let them pass
                return {
                    "X-RateLimit-Limit": str(self.requests_per_minute),
                    "X-RateLimit-Remaining": "unknown",
                    "X-RateLimit-Reset": "unknown"
                }

        remaining = max(0, self.requests_per_minute - request_count)
        
        headers = {
            "X-RateLimit-Limit": str(self.requests_per_minute),
            "X-RateLimit-Remaining": str(remaining),
            "X-RateLimit-Reset": str(int(time.time() + ttl))
        }

        if request_count > self.requests_per_minute:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded",
                headers=headers
            )

        return headers
