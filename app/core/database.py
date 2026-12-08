
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.core.config import settings


# Default local database
DATABASE_URL = settings.DATABASE_URL

# Use temporary storage on Vercel
if (
    os.getenv("VERCEL")
    and DATABASE_URL == "sqlite:///./exam_system.db"
):
    DATABASE_URL = "sqlite:////tmp/exam_system.db"


# SQLite configuration
connect_args = {}

if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}


engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


Base = declarative_base()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
