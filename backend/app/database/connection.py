import logging
from typing import Generator
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, Session
import pymysql

from app.core.config import settings

logger = logging.getLogger(__name__)


def create_db_if_not_exists():
    """Ensure the MySQL database exists before creating tables."""
    if settings.DB_TYPE.lower() == "mysql" and not settings.DATABASE_URL:
        try:
            password = settings.MYSQL_PASSWORD or ""
            # Connect to MySQL server without specific database
            conn = pymysql.connect(
                host=settings.MYSQL_HOST,
                port=settings.MYSQL_PORT,
                user=settings.MYSQL_USER,
                password=password,
                charset="utf8mb4"
            )
            try:
                with conn.cursor() as cursor:
                    cursor.execute(
                        f"CREATE DATABASE IF NOT EXISTS `{settings.MYSQL_DATABASE}` "
                        "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
                    )
                conn.commit()
                logger.info(f"Database `{settings.MYSQL_DATABASE}` verified/created.")
            finally:
                conn.close()
        except Exception as e:
            logger.warning(
                f"Could not auto-create MySQL database `{settings.MYSQL_DATABASE}`: {e}. "
                "Will attempt direct connection using configured URL."
            )


# Initialize DB creation check
try:
    create_db_if_not_exists()
except Exception as e:
    logger.warning(f"Error checking MySQL database: {e}")

# Build engine
db_uri = settings.sqlalchemy_database_uri
connect_args = {}
if db_uri.startswith("sqlite"):
    connect_args["check_same_thread"] = False
else:
    connect_args = {
        "connect_timeout": 5
    }

def get_verified_engine():
    global db_uri
    try:
        eng = create_engine(
            db_uri,
            pool_pre_ping=True,
            pool_recycle=3600,
            echo=False,
            connect_args=connect_args
        )
        # Verify connection immediately
        with eng.connect() as test_conn:
            test_conn.execute(text("SELECT 1"))
        logger.info(f"Connected to database successfully using URI: {db_uri.split('@')[-1] if '@' in db_uri else db_uri}")
        return eng
    except Exception as e:
        logger.warning(
            f"Database connection to {db_uri} could not be established: {e}. "
            "Please configure valid MySQL credentials in backend/.env (MYSQL_USER and MYSQL_PASSWORD). "
            "Falling back to SQLite (sqlite:///./livingbooks_ai.db) for development."
        )
        sqlite_eng = create_engine(
            "sqlite:///./livingbooks_ai.db",
            connect_args={"check_same_thread": False}
        )
        return sqlite_eng

engine = get_verified_engine()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """Dependency to provide a transactional database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

