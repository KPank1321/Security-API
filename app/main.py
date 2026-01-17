from fastapi import FastAPI
from app.middleware.rate_limit import RateLimitMiddleware
from app.middleware.audit import AuditMiddleware
from app.api import bookings, audit
from app.db.base import Base
from app.db.session import engine


app = FastAPI(title="Security API")


app.add_middleware(RateLimitMiddleware)

app.add_middleware(AuditMiddleware)


app.include_router(bookings.router)
app.include_router(audit.router)


Base.metadata.create_all(bind=engine)
