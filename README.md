# API Key Management Backend Implementation

This is my FastAPI backend service that manages API keys, tracks usage, and rate limits operations using Redis and postgres.

## Features
- API Key Generation using secrets module.
- Database Integration with SQLAlchemy and postgres asyncpg.
- Tracks how many times a key was used.
- Rate Limiting 10 requests / minute using redis.
- Dependency Injection guard `verify_api_key`.

## Tech Stack
- Python FastAPI
- PostgreSQL Database
- SQLAlchemy (Async)
- Pydantic
- Redis

## Setup Instructions

1. **Install Python Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Database setup:**
   Make sure to put your neon/supabase Postgres URL and Upstash Redis URL in the `.env` file first.

3. **Start the server:**
   ```bash
   python -m uvicorn app.main:app --reload
   ```

## 📚 API Usage & Endpoints

- **Swagger Documentation:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

### `POST /api-keys/`
Generates a new valid API Key. Store the string given; it is the *only* time it is displayed in plaintext!

### `GET /secure/secure-data`
A sample controller verifying standard access tokens constraint logic.
* **Header Required:** `X-API-Key: {YOUR_API_KEY_HERE}`
* **Response Details:** Validates limits via Redis and retrieves hidden JSON structure. If passed effectively, Redis pushes header responses like `X-RateLimit-Remaining: 9`. When out of attempts, returns standard 429 Too Many Requests.

## 📦 Import Postman Tests
A complete testing workflow is inside `backend_collection.json`. Simply import this file directly into the Postman application or via Newman!

### Folder Structure Overview

```text
├── app/
│   ├── api/          # APIRouter definitions
│   ├── core/         # Core singletons (config, rate limiter, ID gen)
│   ├── db/           # Session management & migrations/startup (Redis + SQLA)
│   ├── dependencies/ # Dependables (auth decorators)
│   ├── models/       # ORM Tables
│   ├── schemas/      # JSON/Pydantic serialization constraints
│   ├── services/     # SQL execution logic separation from router domains
│   └── main.py       # ASGI Mount
├── .env.example
├── docker-compose.yml
└── requirements.txt
```
