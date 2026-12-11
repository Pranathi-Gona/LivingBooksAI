import os
from typing import List, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
    
    PROJECT_NAME: str = "LivingBooks AI"
    API_V1_STR: str = "/api"
    
    # Security
    SECRET_KEY: str = Field(default="livingbooks-ai-secret-key-production-replace-in-env-32-chars-min", validation_alias="SECRET_KEY")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    # Database
    DB_TYPE: str = Field(default="mysql", validation_alias="DB_TYPE")  # "mysql" or "sqlite"
    MYSQL_HOST: str = Field(default="localhost", validation_alias="MYSQL_HOST")
    MYSQL_PORT: int = Field(default=3306, validation_alias="MYSQL_PORT")
    MYSQL_USER: str = Field(default="root", validation_alias="MYSQL_USER")
    MYSQL_PASSWORD: str = Field(default="", validation_alias="MYSQL_PASSWORD")
    MYSQL_DATABASE: str = Field(default="livingbooks_ai", validation_alias="MYSQL_DATABASE")
    DATABASE_URL: Optional[str] = Field(default=None, validation_alias="DATABASE_URL")
    
    # Uploads & Storage
    UPLOAD_DIR: str = Field(default="uploads", validation_alias="UPLOAD_DIR")
    MAX_UPLOAD_SIZE_MB: int = 50
    
    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]
    
    # AI configuration
    GEMINI_API_KEY: Optional[str] = Field(default=None, validation_alias="GEMINI_API_KEY")
    OPENAI_API_KEY: Optional[str] = Field(default=None, validation_alias="OPENAI_API_KEY")
    AI_MODEL: str = Field(default="gemini-1.5-flash", validation_alias="AI_MODEL")
    AI_PROVIDER: str = Field(default="gemini", validation_alias="AI_PROVIDER")  # "gemini", "openai", "offline"

    @property
    def sqlalchemy_database_uri(self) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL
        if self.DB_TYPE.lower() == "sqlite":
            return "sqlite:///./livingbooks_ai.db"
        # PyMySQL connection URL
        password = self.MYSQL_PASSWORD or ""
        return f"mysql+pymysql://{self.MYSQL_USER}:{password}@{self.MYSQL_HOST}:{self.MYSQL_PORT}/{self.MYSQL_DATABASE}?charset=utf8mb4"


settings = Settings()
