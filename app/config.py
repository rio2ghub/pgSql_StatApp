"""
Application configuration using Pydantic settings.
Loads configuration from environment variables or .env file.
"""

from pydantic_settings import BaseSettings
from typing import Optional
from urllib.parse import quote_plus


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database
    database_url: Optional[str] = None
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "stats_db"
    postgres_user: str = "postgres"
    postgres_password: str = "postgres"
    postgres_sslmode: str = "disable"
    sqlalchemy_echo: bool = False
    
    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_title: str = "Football Stats API"
    api_version: str = "1.0.0"
    api_description: str = "RESTful API for football player and team statistics"
    
    # Environment
    environment: str = "development"
    debug: bool = True
    # Whether the app should auto-create DB tables on startup
    initialize_db: bool = False
    
    # Client
    api_base_url: str = "http://localhost:8000"
    output_dir: str = "client/output"
    # Optional sample data path (can be set via SAMPLE_DATA_PATH in .env)
    sample_data_path: Optional[str] = None
    
    @property
    def resolved_database_url(self) -> str:
        """Return a usable database URL, building it from individual vars if needed."""
        if self.database_url:
            return self.database_url

        user = quote_plus(self.postgres_user)
        password = quote_plus(self.postgres_password)
        return (
            f"postgresql://{user}:{password}@{self.postgres_host}:"
            f"{self.postgres_port}/{self.postgres_db}?sslmode={self.postgres_sslmode}"
        )

    class Config:
        """Pydantic configuration."""
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Singleton instance
settings = Settings()
