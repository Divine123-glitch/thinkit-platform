"""Public and admin course endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Admin
from app.schemas import CoursePayload
from app.security import AuthService
from app.services import CourseService

router=APIRouter(prefix="/api",tags=["courses"])

@router.get("/courses")
def public_courses(db: Session=Depends(get_db)):
    return CourseService.list_public(db)

@router.get("/admin/courses")
def admin_courses(admin: Admin=Depends(AuthService.current_admin),db: Session=Depends(get_db)):
    return CourseService.list_admin(db)

@router.post("/admin/courses")
def create_course(payload: CoursePayload,admin: Admin=Depends(AuthService.current_admin),db: Session=Depends(get_db)):
    return CourseService.save(db,payload,admin)

@router.put("/admin/courses/{course_id}")
def update_course(course_id: int,payload: CoursePayload,admin: Admin=Depends(AuthService.current_admin),db: Session=Depends(get_db)):
    return CourseService.save(db,payload,admin,course_id)

@router.delete("/admin/courses/{course_id}")
def delete_course(course_id: int,admin: Admin=Depends(AuthService.current_admin),db: Session=Depends(get_db)):
    return CourseService.delete(db,course_id,admin)
