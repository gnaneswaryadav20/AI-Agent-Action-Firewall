import uuid

from backend.app.models.security import (
    SecurityRequest,
    RiskAssessment,
    SecurityDecision
)

from backend.app.services.audit_service import create_audit_log

from firewall_engine.decision_engine.decision import make_decision


def intercept_request(request, db):

    request_id = str(uuid.uuid4())

    # 1. Record incoming request

    request_record = SecurityRequest(

        request_id=request_id,

        agent_id=request.agent_id,

        user_id=request.user_id,

        action=request.action,

        resource=request.resource,

        sensitivity=request.sensitivity
    )

    db.add(request_record)

    # 2. Record request received

    create_audit_log(
        db,
        request_id,
        "REQUEST_RECEIVED",
        {
            "agent_id": request.agent_id,
            "action": request.action
        }
    )

    # 3. Analyze the request

    result = make_decision(request)

    # 4. Store risk assessment

    risk_record = RiskAssessment(

        request_id=request_id,

        risk_score=result["risk_score"]
    )

    db.add(risk_record)

    # 5. Determine approval status

    if result["decision"] == "REQUIRE_APPROVAL":

        approval_status = "PENDING"

    else:

        approval_status = "NOT_REQUIRED"

    # 6. Store security decision

    decision_record = SecurityDecision(

        request_id=request_id,

        policy_result=result["policy_result"],

        decision=result["decision"],

        approval_status=approval_status
    )

    db.add(decision_record)

    # 7. Create final audit event

    create_audit_log(
        db,
        request_id,
        "SECURITY_DECISION",
        {
            "risk_score": result["risk_score"],
            "decision": result["decision"],
            "approval_status": approval_status
        }
    )

    # 8. Commit transaction

    db.commit()

    return {

        "request_id": request_id,

        "agent_id": request.agent_id,

        "action": request.action,

        "risk_score": result["risk_score"],

        "policy_result": result["policy_result"],

        "decision": result["decision"],

        "approval_status": approval_status

    }