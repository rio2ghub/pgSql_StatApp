"""
SQLAlchemy session factory for database transactions.
"""

from sqlalchemy.orm import sessionmaker, Session
from app.database.connection import engine
import logging

logger = logging.getLogger(__name__)

# Create session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)


def get_db() -> Session:
    """
    Dependency function to get a database session.
    Used as a FastAPI dependency in route handlers.
    
    Yields:
        Session: SQLAlchemy database session
    """
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        logger.error(f"Database session error: {e}")
        db.rollback()
        raise
    finally:
        db.close()
