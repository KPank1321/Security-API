from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.db.base import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)

    api_key = Column(String, nullable=True)
    status_code = Column(Integer, nullable=False)

    method = Column(String, nullable=False)
    path = Column(String, nullable=False)
    client_ip = Column(String, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
