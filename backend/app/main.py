from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import engine, Base
import app.models.entities  # Ensures all models are registered

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description="Production-grade AI Resume Analyzer and Intelligent Resume Builder API with layout preservation."
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API Routers
from app.api.v1.resumes import router as resumes_router
from app.api.v1.job_roles import router as job_roles_router
from app.api.v1.job_descriptions import router as job_desc_router
from app.api.v1.suggestions import router as suggestions_router
from app.api.v1.exports import router as exports_router

app.include_router(resumes_router, prefix=settings.API_V1_STR)
app.include_router(job_roles_router, prefix=settings.API_V1_STR)
app.include_router(job_desc_router, prefix=settings.API_V1_STR)
app.include_router(suggestions_router, prefix=settings.API_V1_STR)
app.include_router(exports_router, prefix=settings.API_V1_STR)

@app.get("/health", tags=["Health"])
def health_check():
    """Health check endpoint for container orchestrators and monitoring."""
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "version": settings.PROJECT_VERSION,
        "environment": settings.ENV,
        "ai_provider": settings.AI_PROVIDER,
        "has_openai_key": bool(settings.OPENAI_API_KEY)
    }

@app.get("/", tags=["Root"])
def root():
    return {
        "message": "AI Resume Platform API is active.",
        "docs_url": "/docs",
        "health_check": "/health"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
