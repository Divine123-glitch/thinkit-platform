"""FastAPI application entry point: middleware, static media and router assembly."""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
from app.config import settings
from app.database import SessionLocal, initialize_database
from app.models import Base
from app.routers import admin, auth, content, courses, uploads
from app.services import BootstrapService

@asynccontextmanager
async def lifespan(app: FastAPI):
    if settings.ENVIRONMENT != "production":
        initialize_database()
        with SessionLocal() as db:
            BootstrapService.seed(db)
    yield

app=FastAPI(title="ThinkItTechIt API",version=settings.APP_VERSION,lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.FRONTEND_ORIGINS),
    allow_methods=["GET","POST","PUT","DELETE"],
    allow_headers=["Content-Type"],
    allow_credentials=True,
)
app.add_middleware(SessionMiddleware,secret_key=settings.APP_SECRET_KEY,
                   session_cookie="thinkit_admin_session",same_site="strict",
                   https_only=settings.COOKIE_SECURE,max_age=60*60*8)
app.mount("/uploads",StaticFiles(directory=settings.UPLOAD_DIR),name="uploads")

@app.get("/api/health",tags=["system"])
def health():
    return {"ok":True,"service":"ThinkItTechIt API","version":settings.APP_VERSION}

app.include_router(auth.router)
app.include_router(courses.router)
app.include_router(content.router)
app.include_router(uploads.router)
app.include_router(admin.router)
