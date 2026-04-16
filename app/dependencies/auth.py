from fastapi import Security, HTTPException, status, Depends, Request, Response
from fastapi.security import APIKeyHeader
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.services.api_key_service import ApiKeyService
from app.models.api_key import ApiKey
from app.core.rate_limit import RateLimiter

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

async def verify_api_key(
    request: Request,
    response: Response,
    api_key: str = Security(api_key_header),
    db: AsyncSession = Depends(get_db)
) -> ApiKey:
    # check if they gave us a header at all
    if not api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing API Key header",
        )

    service = ApiKeyService(db)
    db_key = await service.get_by_key(api_key)

    if not db_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API Key",
        )
    
    if not db_key.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="API Key has been disabled",
        )

    # rate limit stuff
    limiter = RateLimiter()
    headers = await limiter.check_rate_limit(api_key)
    
    # attach headers to response
    for k, v in headers.items():
        response.headers[k] = v

    # +1 to usage
    await service.increment_usage(db_key)

    return db_key
