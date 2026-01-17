from sqlalchemy.orm import Session

from app.db.models.audit import AuditLog


def create_audit_log(
    db: Session,
    api_key: str | None,
    status_code: int,
    method: str,
    path: str,
    client_ip: str | None,
):
    audit = AuditLog(
        api_key=api_key,
        status_code=status_code,
        method=method,
        path=path,
        client_ip=client_ip,
    )

    db.add(audit)
    db.commit()
    db.refresh(audit)

    return audit
