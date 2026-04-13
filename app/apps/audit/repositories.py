from __future__ import annotations

from sqlalchemy import select

from sqlalchemy.orm import Session

from app.apps.audit.models import AuditLog


class AuditRepository:

    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, data: dict) -> AuditLog:
        log = AuditLog(**data)
        self.db.add(log)
        self.db.commit()
        self.db.refresh(log)
        return log

    def list(
        self,
        *,
        user_id: int | None = None,
        start_date=None,
        end_date=None,
        action: str | None = None,
        limit: int = 50,
        offset=0,
    ) -> list[AuditLog]:
        stmt = select(AuditLog)

        if user_id:
            stmt = stmt.where(AuditLog.user_id == user_id)

        if start_date:
            stmt = stmt.where(AuditLog.created_at >= start_date)

        if end_date:
            stmt = stmt.where(AuditLog.created_at <= end_date)

        if action:
            stmt = stmt.where(AuditLog.action == action)

        stmt = stmt.order_by(AuditLog.id.desc()).offset(offset).limit(limit)

        return self.db.scalars(stmt).all()
