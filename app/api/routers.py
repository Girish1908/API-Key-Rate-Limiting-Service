from fastapi import APIRouter
from app.api.endpoints import api_keys, secure

api_router = APIRouter()

api_router.include_router(api_keys.router, prefix="/api-keys", tags=["API Keys"])
api_router.include_router(secure.router, prefix="/secure", tags=["Protected Data"])
