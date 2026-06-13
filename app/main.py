"""FastAPI application for yex student management system."""
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.config import LOG_LEVEL
from app.models import Base
from app.database import engine
from app.routes import router as student_router

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def init_db() -> None:
    """Initialize database by creating all tables."""
    logger.info("Initializing database...")
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler for startup and shutdown events."""
    logger.info("Starting yex application...")
    init_db()
    yield
    logger.info("Shutting down yex application...")


app = FastAPI(
    title="yex - Student Management API",
    description="A REST API for managing student records",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(student_router)


@app.get("/health", tags=["health"])
def health_check() -> dict:
    """Health check endpoint."""
    return {"status": "healthy", "service": "yex"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)