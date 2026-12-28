from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Text
)

from datetime import datetime, timezone

from backend.app.database.db import Base


class SecurityRequest(Base):

    __tablename__ = "security_requests"

    id = Column(Integer, primary_key=True, index=True)

    request_id = Column(String, unique=True, index=True)

    agent_id = Column(String)

    user_id = Column(String)

    action = Column(String)

    resource = Column(String)

    sensitivity = Column(String)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


class RiskAssessment(Base):

    __tablename__ = "risk_assessments"

    id = Column(Integer, primary_key=True, index=True)

    request_id = Column(
        String,
        ForeignKey("security_requests.request_id")
    )

    risk_score = Column(Integer)

    assessed_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


class SecurityDecision(Base):

    __tablename__ = "security_decisions"

    id = Column(Integer, primary_key=True, index=True)

    request_id = Column(
        String,
        ForeignKey("security_requests.request_id")
    )

    policy_result = Column(String)

    decision = Column(String)

    approval_status = Column(
        String,
        default="NOT_REQUIRED"
    )

    decided_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)

    request_id = Column(String, index=True)

    event_type = Column(String)

    details = Column(Text)

    timestamp = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )