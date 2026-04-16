import secrets
from app.core.config import settings

def generate_api_key() -> str:
    """Generates a secure, URL-safe random API key."""
    random_str = secrets.token_urlsafe(32)
    return f"{settings.API_KEY_PREFIX}{random_str}"
