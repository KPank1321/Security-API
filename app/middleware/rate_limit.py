from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from app.core.api_keys import API_KEYS
from app.core.ratelimiter import rate_limiter
from app.core.ratelimit_config import RATE_LIMITS


class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        api_key = request.headers.get("x-api-key")
        ip = request.client.host if request.client else "unknown"

        role = API_KEYS.get(api_key, "anonymous")
        limits = RATE_LIMITS[role]

        key = f"{role}:{api_key or ip}"

        allowed = rate_limiter.is_allowed(
            key=key,
            limit=limits["requests"],
            window=limits["window"],
        )

        if not allowed:
            return JSONResponse(
                status_code=429,
                content={"detail": "Too many requests"},
                headers={
                    "Retry-After": str(limits["window"])
                }
            )

        return await call_next(request)
