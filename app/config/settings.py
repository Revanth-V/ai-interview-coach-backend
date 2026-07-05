import os
from logging.config import dictConfig
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # App Settings
    APP_NAME: str = "Adaptive Interview & Learning Coach"
    ENV: str = "development"
    DEBUG: bool = True
    PORT: int = 8000
    HOST: str = "0.0.0.0"

    # Google Gemini & Vertex AI Config
    # If using AI Studio: set GEMINI_API_KEY
    # If using Vertex AI: set GOOGLE_GENAI_USE_VERTEXAI=True, GOOGLE_CLOUD_PROJECT, GOOGLE_CLOUD_LOCATION
    GEMINI_API_KEY: Optional[str] = None
    GOOGLE_CLOUD_PROJECT: Optional[str] = None
    GOOGLE_CLOUD_LOCATION: str = "us-central1"
    GOOGLE_GENAI_USE_VERTEXAI: bool = False
    
    # Model Names (Google ADK default or specific versions)
    DEFAULT_MODEL_NAME: str = "gemini-2.5-flash"  # Latest stable Gemini Flash model
    COORDINATOR_MODEL_NAME: str = "gemini-2.5-flash"
    PLANNER_MODEL_NAME: str = "gemini-2.5-flash"
    RESUME_ANALYZER_MODEL_NAME: str = "gemini-2.5-flash"
    LEARNING_PLANNER_MODEL_NAME: str = "gemini-2.5-flash"
    MOCK_INTERVIEW_MODEL_NAME: str = "gemini-2.5-flash"
    EVALUATION_MODEL_NAME: str = "gemini-2.5-flash"
    FEEDBACK_MODEL_NAME: str = "gemini-2.5-flash"

    # Security Settings (Placeholders for rate limits)
    RATE_LIMIT_PER_MINUTE: int = 60
    MAX_FILE_SIZE_MB: int = 10
    ALLOWED_MIME_TYPES: list[str] = [
        "application/pdf",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",  # docx
        "text/plain"
    ]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

# Setup logging
def setup_logging():
    dictConfig({
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "default": {
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            },
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "formatter": "default",
                "level": "INFO",
            },
        },
        "root": {
            "handlers": ["console"],
            "level": "INFO",
        },
    })

settings = Settings()
