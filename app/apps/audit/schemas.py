from datetime import datetime
from pydantic import BaseModel


class AuditLogRead(BaseModel):
    id: int
    user_id: int | None
    event_type: str
    severity: str
    action: str
    resource: str
    method: str
    path: str
    status_code: int
    ip_address: str | None
    created_at: datetime

    model_config = {"from_attributes": True}
