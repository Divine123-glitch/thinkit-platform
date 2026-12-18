"""Admin-only audit endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Admin, AuditLog
from app.security import AuthService

router=APIRouter(prefix="/api/admin",tags=["administration"])

@router.get("/audit-log")
def audit_log(admin: Admin=Depends(AuthService.current_admin),db: Session=Depends(get_db)):
    rows=db.scalars(select(AuditLog).order_by(AuditLog.id.desc()).limit(100)).all()
    return [{"username":r.username,"action":r.action,"target":r.target,"created_at":r.created_at.isoformat()} for r in rows]
