"""Application settings and allowed content types."""
import os
from pathlib import Path

class Settings:
    BASE_DIR = Path(__file__).resolve().parent.parent
    UPLOAD_DIR = BASE_DIR / "uploads"
    ENVIRONMENT = os.getenv("APP_ENV", "development").lower()
    DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'thinkit.db'}")
    if DATABASE_URL.startswith("postgres://"):
        DATABASE_URL = "postgresql+psycopg://" + DATABASE_URL[len("postgres://"):]
    elif DATABASE_URL.startswith("postgresql://"):
        DATABASE_URL = "postgresql+psycopg://" + DATABASE_URL[len("postgresql://"):]
    APP_SECRET_KEY = os.getenv("APP_SECRET_KEY", "local-dev-only-change-before-deploy")
    COOKIE_SECURE = os.getenv("COOKIE_SECURE", "true" if ENVIRONMENT == "production" else "false").lower() == "true"
    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
    FRONTEND_ORIGINS = tuple(
        origin.strip()
        for origin in os.getenv(
            "FRONTEND_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173"
        ).split(",")
        if origin.strip()
    )
    S3_BUCKET = os.getenv("S3_BUCKET")
    S3_REGION = os.getenv("S3_REGION", "us-east-1")
    S3_ENDPOINT_URL = os.getenv("S3_ENDPOINT_URL")
    S3_ACCESS_KEY_ID = os.getenv("S3_ACCESS_KEY_ID")
    S3_SECRET_ACCESS_KEY = os.getenv("S3_SECRET_ACCESS_KEY")
    S3_PUBLIC_BASE_URL = os.getenv("S3_PUBLIC_BASE_URL", "").rstrip("/")
    S3_STORAGE_ENABLED = all(
        (S3_BUCKET, S3_ACCESS_KEY_ID, S3_SECRET_ACCESS_KEY, S3_PUBLIC_BASE_URL)
    )
    APP_VERSION = "0.4.2"
    CONTENT_TYPES = {"events", "projects", "opportunities", "team", "campuses", "testimonials", "partners", "community", "products"}

settings = Settings()
if settings.ENVIRONMENT == "production":
    if len(settings.APP_SECRET_KEY) < 32 or settings.APP_SECRET_KEY == "local-dev-only-change-before-deploy":
        raise RuntimeError("APP_SECRET_KEY must be a unique value of at least 32 characters in production")
    if not settings.DATABASE_URL.startswith("postgresql+psycopg://"):
        raise RuntimeError("Production DATABASE_URL must point to PostgreSQL")
    if not settings.S3_STORAGE_ENABLED:
        raise RuntimeError(
            "Production uploads require S3_BUCKET, S3_ACCESS_KEY_ID, "
            "S3_SECRET_ACCESS_KEY and S3_PUBLIC_BASE_URL"
        )
settings.UPLOAD_DIR.mkdir(exist_ok=True)
