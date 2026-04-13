import asyncio
from collections import deque

from app.database import SessionLocal
from app.apps.audit.services import AuditService

queue = deque()


async def log_worker():
    while True:
        if queue:
            item = queue.popleft()
            db = SessionLocal()
            try:
                service = AuditService(db)
                service.log_event(item)
            finally:
                db.close()
        await asyncio.sleep(0.01)
