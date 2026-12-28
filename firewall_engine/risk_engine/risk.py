SENSITIVITY_SCORES = {
    "normal": 10,
    "confidential": 40,
    "restricted": 70
}

ACTION_SCORES = {
    "read_data": 0,
    "send_email": 10,
    "update_data": 15,
    "delete_data": 25,
    "transfer_funds": 30
}


def calculate_risk(action):

    sensitivity = action.sensitivity.lower()
    operation = action.action.lower()

    if sensitivity not in SENSITIVITY_SCORES:
        raise ValueError("Unknown sensitivity level")

    if operation not in ACTION_SCORES:
        raise ValueError("Unknown action type")

    risk_score = (
        SENSITIVITY_SCORES[sensitivity]
        + ACTION_SCORES[operation]
    )

    return min(risk_score, 100)