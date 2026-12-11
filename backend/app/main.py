import os
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError

from app.core.config import settings
from app.database.connection import engine, create_db_if_not_exists
from app.models import Base
from app.api.routes import (
    auth,
    books,
    reader,
    ai,
    quizzes,
    flashcards,
    notes,
    bookmarks,
    analytics,
    search,
    settings as user_settings
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("livingbooks_ai")


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup actions
    logger.info("Initializing LivingBooks AI Backend...")
    try:
        # Create MySQL database if needed
        create_db_if_not_exists()
        # Create all database tables
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables verified and initialized successfully.")
    except Exception as e:
        logger.error(f"Database initialization warning: {e}")

    # Ensure upload directories
    for sub in ["pdfs", "covers"]:
        p = os.path.join(settings.UPLOAD_DIR, sub)
        os.makedirs(p, exist_ok=True)

    yield
    # Shutdown actions
    logger.info("LivingBooks AI Backend shutting down.")


app = FastAPI(
    title="LivingBooks AI – Intelligent eBook Learning and Personal Knowledge Platform",
    description="Intelligent digital reading platform that transforms ordinary PDF books into interactive learning experiences.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Centralized Exception Handlers
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = []
    for err in exc.errors():
        field = " -> ".join(str(loc) for loc in err.get("loc", []))
        errors.append(f"{field}: {err.get('msg')}")
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": "; ".join(errors), "errors": exc.errors()}
    )


@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception on {request.method} {request.url}: {exc}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "An internal server error occurred. Please try again later."}
    )


# Register API Routers
api_v1 = settings.API_V1_STR
app.include_router(auth.router, prefix=api_v1)
app.include_router(books.router, prefix=api_v1)
app.include_router(reader.router, prefix=api_v1)
app.include_router(ai.router, prefix=api_v1)
app.include_router(quizzes.router, prefix=api_v1)
app.include_router(flashcards.router, prefix=api_v1)
app.include_router(notes.router, prefix=api_v1)
app.include_router(bookmarks.router, prefix=api_v1)
app.include_router(analytics.router, prefix=api_v1)
app.include_router(search.router, prefix=api_v1)
app.include_router(user_settings.router, prefix=api_v1)


@app.get("/")
def root():
    return {
        "project": "LivingBooks AI – Intelligent eBook Learning and Personal Knowledge Platform",
        "status": "online",
        "documentation": "/docs",
        "api_v1": settings.API_V1_STR
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
