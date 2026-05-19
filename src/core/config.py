"""Configuration management for Incident Commander."""

from pydantic_settings import BaseSettings
from pydantic import Field
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Application
    app_name: str = "Incident Commander"
    app_version: str = "1.0.0"
    debug: bool = False
    environment: str = "production"
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8080
    workers: int = 4
    
    # Database
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/incident_commander"
    database_pool_size: int = 20
    database_max_overflow: int = 10
    
    # Redis
    redis_url: str = "redis://localhost:6379/0"
    
    # MiMo AI
    mimo_api_key: str = ""
    mimo_api_url: str = "https://api.mimo.xiaomi.com/v1"
    mimo_model: str = "mimo-7b"
    mimo_max_tokens: int = 4096
    mimo_temperature: float = 0.7
    
    # Webhooks
    pagerduty_webhook_secret: Optional[str] = None
    datadog_api_key: Optional[str] = None
    grafana_api_key: Optional[str] = None
    slack_webhook_url: Optional[str] = None
    
    # Rate Limiting
    rate_limit_per_minute: int = 60
    
    # Logging
    log_level: str = "INFO"
    log_format: str = "json"
    
    class Config:
        env_file = ".env"
        env_prefix = "IC_"


settings = Settings()
