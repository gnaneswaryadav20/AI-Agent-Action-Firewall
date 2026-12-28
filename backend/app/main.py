from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from backend.app.database.db import engine, Base, get_db
from backend.app.models import security
from backend.app.schemas.security import SecurityRequest
from firewall_engine.interceptor.interceptor import intercept_request

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="MS03 - AI Agent Action Firewall",
    description="Enterprise AI Agent Security Platform",
    version="2.0.0"
)

@app.get("/")
def home():
    return {
        "status": "online",
        "project": "AI Agent Action Firewall",
        "version": "2.0.0"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/analyze")
def analyze_request(
    request: SecurityRequest,
    db: Session = Depends(get_db)
):
    result = intercept_request(request, db)
    return result

@app.get("/security/requests")
def get_security_requests(db: Session = Depends(get_db)):
    requests = db.query(security.SecurityRequest).all()
    return {
        "total": len(requests),
        "requests": requests
    }

@app.get("/security/decisions")
def get_security_decisions(db: Session = Depends(get_db)):
    decisions = db.query(security.SecurityDecision).all()

    result = []

    for item in decisions:
        result.append({
            "request_id": item.request_id,
            "policy_result": item.policy_result,
            "decision": item.decision,
            "approval_status": item.approval_status
        })

    return result

@app.get("/security/audit-logs")
def get_audit_logs(db: Session = Depends(get_db)):
    logs = db.query(security.AuditLog).all()

    return [
        {
            "request_id": item.request_id,
            "event_type": item.event_type,
            "details": item.details,
            "timestamp": item.timestamp
        }
        for item in logs
    ]