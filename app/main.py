from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api.routers import api_router
from app.core.config import settings
from app.db.init_db import init_db
from app.db.redis import check_redis_connection

@asynccontextmanager
async def lifespan(app: FastAPI):
    # init stuff
    await check_redis_connection()
    await init_db()
    yield
    # Shutdown Events

app = FastAPI()

app.include_router(api_router)
