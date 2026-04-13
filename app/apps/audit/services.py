from __future__ import annotations

from sqlalchemy.orm import Session

from app.apps.audit.repositories import AuditRepository
from app.apps.audit.models import AuditLog


class AuditService:
    def __init__(self, db: Session) -> None:
        self.repo = AuditRepository(db)

    def log_event(self, data: dict) -> AuditLog:
        return self.repo.create(data)

    def get_logs(self, **filters):
        return self.repo.list(**filters)
