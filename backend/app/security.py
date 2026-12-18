"""Password hashing, session authentication and admin dependency."""
import hashlib, hmac
from fastapi import Depends, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Admin

class PasswordManager:
    ITERATIONS = 310_000
    @classmethod
    def hash(cls, password: str, salt: bytes) -> bytes:
        return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, cls.ITERATIONS)
    @classmethod
    def verify(cls, password: str, salt_hex: str, expected_hex: str) -> bool:
        salt, expected = bytes.fromhex(salt_hex), bytes.fromhex(expected_hex)
        return hmac.compare_digest(cls.hash(password, salt), expected)

class AuthService:
    @staticmethod
    def authenticate(username: str, password: str, db: Session) -> Admin | None:
        admin = db.scalar(select(Admin).where(Admin.username == username))
        if not admin:
            PasswordManager.hash(password, b"\x00" * 32)
            return None
        return admin if PasswordManager.verify(password, admin.password_salt, admin.password_hash) else None

    @staticmethod
    def current_admin(request: Request, db: Session = Depends(get_db)) -> Admin:
        username = request.session.get("admin")
        if not username:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Sign in required")
        admin = db.scalar(select(Admin).where(Admin.username == username))
        if not admin:
            request.session.clear()
            raise HTTPException(status_code=401, detail="Sign in required")
        return admin
