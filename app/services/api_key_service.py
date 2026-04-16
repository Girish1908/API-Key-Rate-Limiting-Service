from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.api_key import ApiKey
from app.core.security import generate_api_key

class ApiKeyService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_api_key(self) -> ApiKey:
        key_str = generate_api_key()
        
        db_api_key = ApiKey(api_key=key_str)
        self.db.add(db_api_key)
        await self.db.commit()
        await self.db.refresh(db_api_key)
        
        return db_api_key

    async def get_by_key(self, api_key: str) -> ApiKey | None:
        stmt = select(ApiKey).where(ApiKey.api_key == api_key)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()
        
    async def increment_usage(self, db_key: ApiKey):
        db_key.total_requests += 1
        await self.db.commit()
