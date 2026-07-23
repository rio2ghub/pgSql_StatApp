"""
FastAPI dependencies for database sessions and authentication.
"""

from sqlalchemy.orm import Session
from app.database.session import SessionLocal


def get_db() -> Session:
    """
    Dependency to get database session.
    Yields a SQLAlchemy session object.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
