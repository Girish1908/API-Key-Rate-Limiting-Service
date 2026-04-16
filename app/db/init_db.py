from app.db.session import engine
from app.models.base import Base
# Import all models to ensure they are registered with Base
from app.models.api_key import ApiKey 

async def init_db():
    async with engine.begin() as conn:
        # Create all tables if they don't exist
        await conn.run_sync(Base.metadata.create_all)
