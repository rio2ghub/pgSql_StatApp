"""
SQLAlchemy database engine configuration for PostgreSQL.
"""

from sqlalchemy import create_engine, event
from sqlalchemy.pool import NullPool
from app.config import settings
import logging

logger = logging.getLogger(__name__)

# Choose connect_args based on DB type (SQLite needs check_same_thread)
database_url = settings.resolved_database_url
connect_args = {}
if database_url.startswith("sqlite"):
    connect_args = {"check_same_thread": False, "timeout": 30}
else:
    # For PostgreSQL/psycopg2 use connect_timeout (seconds)
    connect_args = {"connect_timeout": 30}

# Create database engine
engine = create_engine(
    database_url,
    echo=settings.sqlalchemy_echo,
    poolclass=NullPool,  # Recommended for containerized deployments
    connect_args=connect_args,
)


# Test connection on startup
@event.listens_for(engine, "connect")
def receive_connect(dbapi_conn, connection_record):
    """Event listener for successful database connections."""
    logger.debug("PostgreSQL connection established")


@event.listens_for(engine, "close")
def receive_close(dbapi_conn, connection_record):
    """Event listener for database connection close."""
    logger.debug("PostgreSQL connection closed")
