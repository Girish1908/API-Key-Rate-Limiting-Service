from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.services.api_key_service import ApiKeyService
from app.schemas.api_key import ApiKeyCreateResponse, ApiKeyResponse

router = APIRouter()

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=ApiKeyCreateResponse)
async def generate_key(db: AsyncSession = Depends(get_db)):
    # create new key
    service = ApiKeyService(db)
    api_key_obj = await service.create_api_key()
    return api_key_obj
