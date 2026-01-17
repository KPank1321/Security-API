from datetime import datetime
from pydantic import BaseModel
from typing import Optional


class AuditOut(BaseModel):
    id: int
    client_ip: str
    path: Optional[str]
    method: str
    status_code: int
    api_key: Optional[str]
    created_at: datetime

    model_config = {
        "from_attributes": True
    }
