"""Public and admin managed-content endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Admin
from app.schemas import ContentPayload
from app.security import AuthService
from app.services import ContentService

router=APIRouter(prefix="/api",tags=["managed content"])

@router.get("/content/{content_type}")
def public_content(content_type: str,db: Session=Depends(get_db)):
    return ContentService.list_items(db,content_type,public=True)

@router.get("/admin/content/{content_type}")
def admin_content(content_type: str,admin: Admin=Depends(AuthService.current_admin),db: Session=Depends(get_db)):
    return ContentService.list_items(db,content_type)

@router.post("/admin/content/{content_type}")
def create_content(content_type: str,payload: ContentPayload,admin: Admin=Depends(AuthService.current_admin),db: Session=Depends(get_db)):
    return ContentService.save(db,content_type,payload,admin)

@router.put("/admin/content/{content_type}/{item_id}")
def update_content(content_type: str,item_id: int,payload: ContentPayload,admin: Admin=Depends(AuthService.current_admin),db: Session=Depends(get_db)):
    return ContentService.save(db,content_type,payload,admin,item_id)

@router.delete("/admin/content/{content_type}/{item_id}")
def delete_content(content_type: str,item_id: int,admin: Admin=Depends(AuthService.current_admin),db: Session=Depends(get_db)):
    return ContentService.delete(db,content_type,item_id,admin)
