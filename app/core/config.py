from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Application Configuration
    PROJECT_NAME: str = "AIhire Platform"
    VERSION: str = "0.1.0"
    LOG_LEVEL: str = "INFO"
    SECRET_KEY: str = "default-insecure-secret-key"
    FRONTEND_URL: str = "http://localhost:3000"
    
    # Uploads
    MAX_UPLOAD_SIZE: int = 10485760  # Default 10MB
    UPLOAD_DIRECTORY: str = "uploads"
    TEMP_DIRECTORY: str = "temp"
    
    # Database Configuration
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@localhost:5432/aihire"
    
    # Third-Party API Keys
    AIRTABLE_API_KEY: str | None = None
    AIRTABLE_BASE_ID: str | None = None

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
