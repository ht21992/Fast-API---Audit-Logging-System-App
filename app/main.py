from fastapi import FastAPI
import asyncio
from app.middleware import AuditMiddleware
from app.queue import log_worker
from app.apps.audit.router import router as audit_router

app = FastAPI(title="Audit Logging System")

app.add_middleware(AuditMiddleware)

app.include_router(audit_router)

@app.on_event("startup")
async def startup():
    asyncio.create_task(log_worker())


@app.get("/")
def root():
    return {"message": "Audit system running"}
