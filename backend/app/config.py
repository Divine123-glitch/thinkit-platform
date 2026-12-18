"""Application settings and allowed content types."""
import os
from pathlib import Path

class Settings:
    BASE_DIR = Path(__file__).resolve().parent.parent
    UPLOAD_DIR = BASE_DIR / "uploads"
    DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'thinkit.db'}")
    APP_SECRET_KEY = os.getenv("APP_SECRET_KEY", "local-dev-only-change-before-deploy")
    COOKIE_SECURE = os.getenv("COOKIE_SECURE", "false").lower() == "true"
    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
    APP_VERSION = "0.4.2"
    CONTENT_TYPES = {"events", "projects", "opportunities", "team", "campuses", "testimonials", "partners", "community", "products"}

settings = Settings()
settings.UPLOAD_DIR.mkdir(exist_ok=True)
