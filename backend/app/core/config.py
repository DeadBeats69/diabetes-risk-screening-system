"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pathlib import Path
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(BACKEND_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Diabetes Risk Screening System API"
    app_env: str = "development"
    app_secret_key: str = "dev-insecure-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 480

    # Defaults to local SQLite for zero-friction local dev; use postgresql+psycopg://... in .env / Docker
    database_url: str = f"sqlite:///{(BACKEND_DIR / 'diabetes_screening.db').as_posix()}"
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    default_admin_email: str = "admin@screening-demo.org"
    default_admin_password: str = "Admin123!ChangeMe"
    default_staff_email: str = "staff@screening-demo.org"
    default_staff_password: str = "Staff123!ChangeMe"

    @property
    def cors_origin_list(self) -> List[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
