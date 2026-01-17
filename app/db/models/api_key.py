from sqlalchemy import Column, Integer, String, Boolean
from app.db.base import Base


class ApiKey(Base):
    __tablename__ = "api_keys"

    id = Column(Integer, primary_key=True, index=True)
    key_hash = Column(String, unique=True, nullable=False)
    scopes = Column(String, default="read")
    is_active = Column(Boolean, default=True)
