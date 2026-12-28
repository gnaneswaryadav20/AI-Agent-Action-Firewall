BLOCKED_ACTIONS = [
    "transfer_funds"
]

APPROVAL_ACTIONS = [
    "send_email",
    "delete_data"
]


def check_policy(action):

    operation = action.action.lower()
    sensitivity = action.sensitivity.lower()

    if operation in BLOCKED_ACTIONS:
        return "BLOCK"

    if sensitivity == "restricted":
        return "REQUIRE_APPROVAL"

    if operation in APPROVAL_ACTIONS:
        return "REQUIRE_APPROVAL"

    if operation == "update_data":
        return "REQUIRE_APPROVAL"

    return "ALLOW"