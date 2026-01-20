"""Configuration management using environment variables."""

import os
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Application
    APP_NAME: str = "Crypto Prediction System"
    APP_VERSION: str = "2.0.0"
    DEBUG: bool = Field(default=False, description="Debug mode")
    ENVIRONMENT: str = Field(default="development", description="Environment: development, staging, production")

    # API
    API_V1_PREFIX: str = "/api/v1"
    CORS_ORIGINS: str = Field(
        default="http://localhost:5173,http://localhost:3000",
        description="Allowed CORS origins (comma-separated)"
    )

    # Database
    DATABASE_URL: str = Field(
        default="postgresql://user:password@localhost:5432/crypto_prediction",
        description="PostgreSQL database URL"
    )
    DB_POOL_SIZE: int = Field(default=10, description="Database connection pool size")
    DB_MAX_OVERFLOW: int = Field(default=20, description="Database max overflow")

    # Redis
    REDIS_HOST: str = Field(default="localhost", description="Redis host")
    REDIS_PORT: int = Field(default=6379, description="Redis port")
    REDIS_DB: int = Field(default=0, description="Redis database number")
    REDIS_PASSWORD: Optional[str] = Field(default=None, description="Redis password")
    REDIS_URL: Optional[str] = Field(default=None, description="Redis connection URL (overrides host/port)")

    # External APIs
    BINANCE_API_KEY: Optional[str] = Field(default=None, description="Binance API key")
    BINANCE_API_SECRET: Optional[str] = Field(default=None, description="Binance API secret")
    BINANCE_TESTNET: bool = Field(default=True, description="Use Binance testnet")

    # Model Configuration
    MODEL_STORAGE_PATH: str = Field(default="./models", description="Path to store trained models")
    MODEL_CACHE_TTL: int = Field(default=3600, description="Model cache TTL in seconds")
    MAX_MODEL_VERSIONS: int = Field(default=10, description="Maximum number of model versions to keep")

    # Training Configuration
    TRAINING_DATA_PATH: str = Field(default="./data/training", description="Path to training data")
    TRAINING_BATCH_SIZE: int = Field(default=32, description="Training batch size")
    TRAINING_EPOCHS: int = Field(default=100, description="Default training epochs")
    TRAINING_VALIDATION_SPLIT: float = Field(default=0.2, description="Validation split ratio")

    # Prediction Configuration
    PREDICTION_CACHE_TTL: int = Field(default=300, description="Prediction cache TTL in seconds")
    ENSEMBLE_MIN_MODELS: int = Field(default=2, description="Minimum number of models for ensemble")

    # Logging
    LOG_LEVEL: str = Field(default="INFO", description="Logging level")
    LOG_FORMAT: str = Field(default="json", description="Log format: json or text")
    LOG_FILE: Optional[str] = Field(default=None, description="Log file path")

    # Feature Flags
    ENABLE_ADAPTIVE_BEHAVIOR: bool = Field(default=True, description="Enable adaptive behavior service")
    ENABLE_AUTO_TRAINING: bool = Field(default=True, description="Enable automatic training pipeline")
    ENABLE_MODEL_CACHING: bool = Field(default=True, description="Enable model caching")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Global settings instance
settings = Settings()


def get_redis_url() -> str:
    """Get Redis connection URL."""
    if settings.REDIS_URL:
        return settings.REDIS_URL
    
    password_part = f":{settings.REDIS_PASSWORD}@" if settings.REDIS_PASSWORD else ""
    return f"redis://{password_part}{settings.REDIS_HOST}:{settings.REDIS_PORT}/{settings.REDIS_DB}"
