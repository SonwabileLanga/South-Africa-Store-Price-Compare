"""
Configuration settings for the Food Price Crawler API
"""

from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings"""
    
    # API Settings
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Database
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/food_price_crawler"
    POSTGRES_USER: Optional[str] = None
    POSTGRES_PASSWORD: Optional[str] = None
    POSTGRES_DB: Optional[str] = None
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379"
    
    # Scraping Settings
    SCRAPING_INTERVAL_HOURS: int = 6
    MAX_CONCURRENT_SCRAPERS: int = 3
    USER_AGENT: str = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    
    # Development
    DEBUG: bool = True
    LOG_LEVEL: str = "INFO"
    
    # CORS
    BACKEND_CORS_ORIGINS: list = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]
    
    # Frontend URLs (for reference)
    REACT_APP_API_URL: Optional[str] = None
    REACT_APP_WS_URL: Optional[str] = None
    
    class Config:
        env_file = "../.env"
        case_sensitive = True
        extra = "ignore"


# Create settings instance
settings = Settings()

