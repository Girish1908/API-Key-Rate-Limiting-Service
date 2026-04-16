from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class ApiKeyCreateResponse(BaseModel):
    id: UUID
    api_key: str
    created_at: datetime
    is_active: bool
    total_requests: int

    model_config = {
        "from_attributes": True
    }

class ApiKeyResponse(BaseModel):
    id: UUID
    created_at: datetime
    is_active: bool
    total_requests: int
    
    # We carefully don't expose the actual api_key value everywhere
    model_config = {
        "from_attributes": True
    }
