"""Initialize the production database: tables, first administrator, demo content."""
from sqlalchemy import select

from app.config import settings
from app.database import SessionLocal, initialize_database
from app.models import Admin
from app.services import BootstrapService


def main() -> None:
    username, password = settings.ADMIN_USERNAME, settings.ADMIN_PASSWORD
    if not username or not password:
        raise RuntimeError("Set ADMIN_USERNAME and ADMIN_PASSWORD before bootstrapping")

    initialize_database()
    with SessionLocal() as db:
        had_admin = db.scalar(select(Admin.id).limit(1)) is not None
        # seed() creates the administrator only when the table is empty (existing
        # credentials are never replaced) and inserts the demo courses and content
        # the public pages expect when those tables are empty. Safe to re-run.
        BootstrapService.seed(db)
        if db.scalar(select(Admin.id).limit(1)) is None:
            raise RuntimeError("No administrator exists after seeding")
        state = "already existed" if had_admin else "created"
        print(f"Database initialized; administrator {state}; demo content seeded")


if __name__ == "__main__":
    main()
