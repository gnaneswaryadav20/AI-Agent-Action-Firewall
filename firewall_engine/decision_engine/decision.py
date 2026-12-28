from firewall_engine.risk_engine.risk import calculate_risk

from firewall_engine.policies.policy import check_policy


def make_decision(action):

    risk_score = calculate_risk(action)

    policy_result = check_policy(action)

    if policy_result == "BLOCK":

        decision = "BLOCK"

    elif policy_result == "REQUIRE_APPROVAL":

        decision = "REQUIRE_APPROVAL"

    elif risk_score >= 70:

        decision = "BLOCK"

    elif risk_score >= 30:

        decision = "REQUIRE_APPROVAL"

    else:

        decision = "ALLOW"

    return {
        "risk_score": risk_score,
        "policy_result": policy_result,
        "decision": decision
    }