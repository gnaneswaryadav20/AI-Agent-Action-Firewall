import json

from backend.app.models.security import AuditLog


def create_audit_log(
    db,
    request_id,
    event_type,
    details
):

    log = AuditLog(
        request_id=request_id,
        event_type=event_type,
        details=json.dumps(details)
    )

    db.add(log)

    return log