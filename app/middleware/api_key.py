from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from app.core.config import settings


class ApiKeyMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):

        excluded_paths = {
            "/docs",
            "/openapi.json",
            "/redoc",
        }

        if request.url.path in excluded_paths:
            return await call_next(request)

        api_key = request.headers.get("X-API-Key")

        if not api_key or api_key != settings.API_KEY:
            return JSONResponse(
                status_code=403,
                content={"detail": "Invalid or missing API key"},
            )

        response = await call_next(request)
        return response
