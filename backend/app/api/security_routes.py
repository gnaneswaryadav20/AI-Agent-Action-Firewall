from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from backend.app.database.db import get_db

from backend.app.models.security import (
    AuditLog,
    SecurityRequest,
    SecurityDecision
)


router = APIRouter(
    prefix="/security",
    tags=["Security Monitoring"]
)


@router.get("/logs")
def get_logs(db: Session = Depends(get_db)):

    logs = db.query(AuditLog).order_by(
        AuditLog.id.desc()
    ).all()

    return logs


@router.get("/requests")
def get_requests(db: Session = Depends(get_db)):

    requests = db.query(SecurityRequest).order_by(
        SecurityRequest.id.desc()
    ).all()

    return requests


@router.get("/decisions")
def get_decisions(db: Session = Depends(get_db)):

    decisions = db.query(SecurityDecision).order_by(
        SecurityDecision.id.desc()
    ).all()

    return decisions

    from backend.app.api.security_routes import router
    app.include_router(router)