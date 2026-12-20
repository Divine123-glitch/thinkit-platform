"""Create the first production administrator after initializing the database."""
from sqlalchemy import select

from app.config import settings
from app.database import SessionLocal, initialize_database
from app.models import Admin
from app.security import PasswordManager


def main() -> None:
    username, password = settings.ADMIN_USERNAME, settings.ADMIN_PASSWORD
    if not username or not password:
        raise RuntimeError("Set ADMIN_USERNAME and ADMIN_PASSWORD before bootstrapping")

    initialize_database()
    with SessionLocal() as db:
        if db.scalar(select(Admin.id).limit(1)):
            raise RuntimeError("An administrator already exists; refusing to replace credentials")
        import secrets

        salt = secrets.token_bytes(32)
        db.add(
            Admin(
                username=username,
                password_salt=salt.hex(),
                password_hash=PasswordManager.hash(password, salt).hex(),
            )
        )
        db.commit()
    print(f"Created administrator {username!r}")


if __name__ == "__main__":
    main()
