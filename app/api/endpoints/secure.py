from fastapi import APIRouter, Depends
from app.dependencies.auth import verify_api_key
from app.models.api_key import ApiKey

router = APIRouter()

@router.get("/secure-data")
async def get_secure_data(api_key: ApiKey = Depends(verify_api_key)):
    # print(f"key used: {api_key.id}") # debug
    return {
        "message": "Access granted. This is highly classified data.",
        "api_key_used": str(api_key.id),
        "total_requests_by_this_key_so_far": api_key.total_requests
    }
