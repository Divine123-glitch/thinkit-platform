"""Domain services; route handlers delegate persistence and business logic here."""
import json, secrets
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.config import settings
from app.models import Admin, AuditLog, Course, SiteContent
from app.schemas import CoursePayload, ContentPayload
from app.security import PasswordManager

class AuditService:
    @staticmethod
    def record(db: Session, admin: Admin, action: str, target: str = "") -> None:
        db.add(AuditLog(username=admin.username, action=action, target=target[:160]))
        db.commit()

class BootstrapService:
    @staticmethod
    def seed(db: Session) -> None:
        username, password = settings.ADMIN_USERNAME, settings.ADMIN_PASSWORD
        if username and password and not db.scalar(select(Admin.id).limit(1)):
            salt = secrets.token_bytes(32)
            db.add(Admin(username=username, password_salt=salt.hex(), password_hash=PasswordManager.hash(password, salt).hex()))
            db.commit()
        if not db.scalar(select(Course.id).limit(1)):
            db.add_all([
                Course(slug="frontend-development", title="Frontend Development", category="Development", summary="Build responsive web applications with HTML, CSS, JavaScript and React.", duration="8 weeks", level="Beginner / Intermediate", status="Open", published=True),
                Course(slug="backend-development", title="Backend Development", category="Development", summary="Build APIs, database-backed services and secure server-side applications.", duration="10 weeks", level="Intermediate", status="Open", published=True),
                Course(slug="ui-ux-design", title="UI/UX Design", category="Design", summary="Design useful digital experiences, prototypes and design systems.", duration="8 weeks", level="Beginner friendly", status="Open", published=True),
            ]); db.commit()
        if not db.scalar(select(SiteContent.id).limit(1)):
            db.add_all([
                SiteContent(content_type="projects", slug="agrotrack-pulse", title="AgroTrack Pulse", category="BuildLab 1.0", summary="A supply-chain and cold-storage telemetry concept for farming cooperatives.", extra_json=json.dumps({"stack":"React, Node.js, PostgreSQL, MQTT","award":"Demo content"}), published=True),
                SiteContent(content_type="projects", slug="paylink-flow", title="PayLink Flow", category="BuildLab 1.0", summary="A checkout-link concept for micro-merchants.", extra_json=json.dumps({"stack":"Next.js, Express, Redis","award":"Demo content"}), published=True),
                SiteContent(content_type="events", slug="cohort-demo-day", title="Cohort Demo Day", category="Demo Day", summary="A sample event entry. Replace with confirmed event details.", extra_json=json.dumps({"date":"","time":"","location":"","registration_url":""}), published=False),
                SiteContent(content_type="opportunities", slug="frontend-intern-sample", title="Frontend Developer Intern", category="Internship", summary="Sample opportunity. Confirm employer and deadline before publishing.", extra_json=json.dumps({"company":"","location":"","compensation":"","deadline":"","apply_url":""}), published=False),
                SiteContent(content_type="campuses", slug="lagos-campus", title="Lagos Main Innovation Campus", category="Campus", summary="Add approved location and campus information.", extra_json=json.dumps({"city":"Lagos","address":"","image_url":""}), published=False),
            ]); db.commit()

class CourseService:
    @staticmethod
    def serialize(row: Course) -> dict:
        return {key:getattr(row,key) for key in ("id","slug","title","category","summary","duration","level","price","status","image_url","published")}
    @classmethod
    def list_public(cls, db: Session) -> list[dict]:
        return [cls.serialize(row) for row in db.scalars(select(Course).where(Course.published == True).order_by(Course.id)).all()]
    @classmethod
    def list_admin(cls, db: Session) -> list[dict]:
        return [cls.serialize(row) for row in db.scalars(select(Course).order_by(Course.id)).all()]
    @staticmethod
    def save(db: Session, payload: CoursePayload, admin: Admin, course_id: int | None = None) -> dict:
        conflict = db.scalar(select(Course).where(Course.slug == payload.slug, Course.id != (course_id or 0)))
        if conflict: raise HTTPException(409, "A course with this slug already exists")
        row = db.get(Course, course_id) if course_id else Course()
        if course_id and not row: raise HTTPException(404, "Course not found")
        for key,value in payload.model_dump().items(): setattr(row,key,value)
        db.add(row); db.commit(); db.refresh(row)
        AuditService.record(db,admin,"course_updated" if course_id else "course_created",row.slug)
        return CourseService.serialize(row)
    @staticmethod
    def delete(db: Session, course_id: int, admin: Admin) -> dict:
        row=db.get(Course,course_id)
        if not row: raise HTTPException(404,"Course not found")
        slug=row.slug; db.delete(row); db.commit(); AuditService.record(db,admin,"course_deleted",slug)
        return {"ok":True}

class ContentService:
    @staticmethod
    def validate_type(content_type: str) -> None:
        if content_type not in settings.CONTENT_TYPES: raise HTTPException(404,"Unknown content type")
    @staticmethod
    def serialize(row: SiteContent) -> dict:
        return {"id":row.id,"content_type":row.content_type,"slug":row.slug,"title":row.title,"category":row.category,"summary":row.summary,"data":json.loads(row.extra_json or "{}"),"published":row.published}
    @classmethod
    def list_items(cls, db: Session, content_type: str, public: bool=False) -> list[dict]:
        cls.validate_type(content_type)
        query=select(SiteContent).where(SiteContent.content_type==content_type)
        if public: query=query.where(SiteContent.published==True)
        return [cls.serialize(row) for row in db.scalars(query.order_by(SiteContent.id)).all()]
    @classmethod
    def save(cls, db: Session, content_type: str, payload: ContentPayload, admin: Admin, item_id: int | None=None) -> dict:
        cls.validate_type(content_type)
        query=select(SiteContent.id).where(SiteContent.content_type==content_type,SiteContent.slug==payload.slug,SiteContent.id!=(item_id or 0))
        if db.scalar(query): raise HTTPException(409,"An item with this slug already exists")
        row=db.get(SiteContent,item_id) if item_id else SiteContent(content_type=content_type)
        if item_id and (not row or row.content_type!=content_type): raise HTTPException(404,"Content item not found")
        row.slug,row.title,row.category,row.summary=payload.slug,payload.title,payload.category,payload.summary
        row.extra_json,row.published=json.dumps(payload.data),payload.published
        db.add(row);db.commit();db.refresh(row)
        AuditService.record(db,admin,f"{content_type}_{'updated' if item_id else 'created'}",row.slug)
        return cls.serialize(row)
    @classmethod
    def delete(cls, db: Session, content_type: str, item_id: int, admin: Admin) -> dict:
        cls.validate_type(content_type);row=db.get(SiteContent,item_id)
        if not row or row.content_type!=content_type: raise HTTPException(404,"Content item not found")
        slug=row.slug;db.delete(row);db.commit();AuditService.record(db,admin,f"{content_type}_deleted",slug)
        return {"ok":True}
