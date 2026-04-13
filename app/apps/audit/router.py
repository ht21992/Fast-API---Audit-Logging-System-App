from __future__ import annotations

import csv
from io import StringIO


from fastapi import Depends, APIRouter
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.apps.audit.schemas import AuditLogRead
from app.apps.audit.services import AuditService

router = APIRouter(prefix="/audit", tags=["audit"])


@router.get("/", response_model=list[AuditLogRead])
def get_logs(
    user_id: int | None = None,
    limit: int = 50,
    offset: int = 0,
    action: str | None = None,
    db: Session = Depends(get_db),
):
    service = AuditService(db)
    return service.get_logs(user_id=user_id, action=action, limit=limit, offset=offset)


@router.get("/export")
def export_logs(db: Session = Depends(get_db)):
    logs = AuditService(db).get_logs(limit=1000)

    def generate():
        buffer = StringIO()
        writer = csv.writer(buffer)
        writer.writerow(
            [
                "id",
                "user_id",
                "action",
                "event_type",
                "resource",
                "path",
                "ip_address",
                "status",
                "created_at",
            ]
        )

        for log in logs:
            writer.writerow(
                [
                    log.id,
                    log.user_id,
                    log.action,
                    log.event_type,
                    log.resource,
                    log.path,
                    log.ip_address,
                    log.status_code,
                    log.created_at,
                ]
            )

        yield buffer.getvalue()

    return StreamingResponse(generate(), media_type="text/csv")
