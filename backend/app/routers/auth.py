"""Authentication endpoints."""
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Admin
from app.schemas import LoginRequest
from app.security import AuthService, PasswordManager
from app.services import AuditService

router = APIRouter(prefix="/api/auth", tags=["authentication"])

@router.post("/login")
def login(payload: LoginRequest, request: Request, db: Session = Depends(get_db)):
    admin=AuthService.authenticate(payload.username,payload.password,db)
    if not admin: raise HTTPException(status_code=401,detail="Username or password is incorrect")
    request.session.clear();request.session["admin"]=admin.username
    AuditService.record(db,admin,"login")
    return {"username":admin.username}

@router.post("/logout")
def logout(request: Request):
    request.session.clear();return {"ok":True}

@router.get("/me")
def me(request: Request, db: Session = Depends(get_db)):
    admin=AuthService.current_admin(request,db)
    return {"username":admin.username}
