import os
import sys
import logging

# Ensure backend root is on sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from app.core.config import settings
from app.database.connection import engine, create_db_if_not_exists, SessionLocal
from app.models import Base, User
from app.core.security import hash_password

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("init_db")


def init_database():
    logger.info("Checking database configuration...")
    logger.info(f"DB Engine URI: {settings.sqlalchemy_database_uri.split('@')[-1] if '@' in settings.sqlalchemy_database_uri else settings.sqlalchemy_database_uri}")
    
    # Ensure MySQL database exists
    create_db_if_not_exists()

    # Create all tables
    logger.info("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    logger.info("All database tables created successfully.")

    # Create a demo user if none exists
    db = SessionLocal()
    try:
        user_count = db.query(User).count()
        if user_count == 0:
            demo_user = User(
                email="demo@livingbooks.ai",
                full_name="Alex Reader",
                hashed_password=hash_password("password123"),
                is_active=True
            )
            db.add(demo_user)
            db.commit()
            logger.info("Created demo user: demo@livingbooks.ai (password: password123)")
        else:
            logger.info(f"Database contains {user_count} existing user(s).")
    finally:
        db.close()


if __name__ == "__main__":
    init_database()
