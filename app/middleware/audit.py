from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from app.db.session import SessionLocal
from app.services.audit_service import create_audit_log


class AuditMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)

        db = SessionLocal()
        try:
            api_key = request.headers.get("X-API-Key")
            client_ip = request.client.host if request.client else None

            create_audit_log(
                db=db,
                api_key=api_key,
                status_code=response.status_code,
                method=request.method,
                path=request.url.path,
                client_ip=client_ip,
            )
        finally:
            db.close()

        return response
