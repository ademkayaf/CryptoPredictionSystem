"""Initialize database tables."""

from app.infrastructure.database.base import Base, engine
from app.core.logging_config import setup_logging, get_logger

setup_logging()
logger = get_logger(__name__)


def init_db():
    """Create all database tables."""
    logger.info("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created successfully")


if __name__ == "__main__":
    init_db()
