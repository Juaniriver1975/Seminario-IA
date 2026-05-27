from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Autos Analysis AI"
    app_version: str = "0.1.0"
    debug: bool = False
    
    # Databases
    sqlite_url: str = "sqlite:///./sessions.db"
    postgres_url: str = "postgresql+asyncpg://user:password@localhost:5432/autos"
    
    # LLM & External APIs
    openrouter_api_key: str = ""
    llm_model: str = "google/gemini-2.0-flash-001"
    
    allowed_origins: str = "http://localhost:3000,http://localhost:5173,http://localhost:5174"
    log_level: str = "INFO"

    @field_validator("allowed_origins", mode="before")
    @classmethod
    def parse_origins(cls, v: str) -> str:
        return v

    @property
    def origins_list(self) -> list[str]:
        return [o.strip() for o in self.allowed_origins.split(",") if o.strip()]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="allow"
    )


settings = Settings()
