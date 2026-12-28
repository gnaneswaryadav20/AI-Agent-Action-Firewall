from fastapi import FastAPI, HTTPException

from backend.app.schemas.security import SecurityRequest

from firewall_engine.decision_engine.decision import make_decision


app = FastAPI(
    title="AI Agent Action Firewall",
    description="Enterprise AI Agent Action Security System",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "status": "online",
        "project": "MS03 AI Agent Action Firewall"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/analyze")
def analyze_request(request: SecurityRequest):

    try:

        result = make_decision(request)

        return {
            "agent_id": request.agent_id,
            "user_id": request.user_id,
            "action": request.action,
            "resource": request.resource,
            "risk_score": result["risk_score"],
            "policy_result": result["policy_result"],
            "decision": result["decision"]
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )