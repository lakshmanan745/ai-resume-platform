import os
from pathlib import Path
from pydantic_settings import BaseSettings
from typing import List

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR.parent / "data"

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Resume Platform"
    PROJECT_VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Environment
    ENV: str = os.getenv("APP_ENV", "development")
    DATABASE_URL: str = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR}/resume_platform.db")
    
    # AI Provider configuration
    AI_PROVIDER: str = os.getenv("AI_PROVIDER", "openai")  # openai, rule_based
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    
    # Storage
    UPLOAD_DIR: Path = BASE_DIR / "uploads"
    EXPORT_DIR: Path = BASE_DIR / "exports"
    DATA_PATH: Path = DATA_DIR
    
    # Validation & Limits
    MAX_FILE_SIZE_BYTES: int = 15 * 1024 * 1024  # 15 MB
    MAX_PAGE_COUNT: int = 15
    ALLOWED_EXTENSIONS: List[str] = [".pdf", ".docx"]
    ALLOWED_MIME_TYPES: List[str] = [
        "application/pdf",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "application/zip", # DOCX is a zip
        "application/octet-stream"
    ]
    
    # Configurable ATS Scoring Weights (Must sum to 1.0)
    WEIGHT_REQUIRED_SKILLS: float = 0.40
    WEIGHT_EXPERIENCE: float = 0.20
    WEIGHT_PROJECTS: float = 0.15
    WEIGHT_KEYWORDS: float = 0.10
    WEIGHT_EDUCATION: float = 0.10
    WEIGHT_READABILITY: float = 0.05
    
    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8000",
        "http://127.0.0.1:8000"
    ]
    
    class Config:
        case_sensitive = True
        extra = "ignore"

settings = Settings()

# Ensure directories exist
settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
settings.EXPORT_DIR.mkdir(parents=True, exist_ok=True)
