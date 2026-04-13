from __future__ import annotations
import json
from starlette.middleware.base import BaseHTTPMiddleware

from app.queue import queue
from app.security import get_user_id_from_request

SENSITIVE_KEYS = {"password", "token", "access_token", "refresh_token"}


def mask_data(data):
    if not isinstance(data, dict):
        return data

    return {k: ("***" if k.lower() in SENSITIVE_KEYS else v) for k, v in data.items()}


class AuditMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        try:
            body = await request.body()
            body_data = json.loads(body) if body else None
        except Exception:
            body_data = None

        response = await call_next(request)

        log = {
            "user_id": get_user_id_from_request(request),
            "event_type": "api_call",
            "severity": "INFO",
            "action": request.method,
            "resource": request.url.path,
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "ip_address": request.client.host if request.client else None,
            "user_agent": request.headers.get("user-agent"),
            "request_body": mask_data(body_data),
        }

        queue.append(log)

        return response
