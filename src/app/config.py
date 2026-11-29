from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_INSECURE_DEFAULT_API_KEY = "change-me-in-prod"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: str = Field(default="local")
    api_key: str = Field(default=_INSECURE_DEFAULT_API_KEY, min_length=1)
    max_upload_bytes: int = Field(default=10 * 1024 * 1024, gt=0)

    database_url: str = Field(
        default="postgresql+asyncpg://postgres:postgres@localhost:5432/knowledge_assistant"
    )
    redis_url: str = Field(default="redis://localhost:6379/0")
    rabbitmq_url: str = Field(default="amqp://guest:guest@localhost:5672/")

    embedding_dimensions: int = Field(default=1536, gt=0)

    @model_validator(mode="after")
    def validate_api_key_for_environment(self) -> "Settings":
        if self.app_env.lower() != "local" and self.api_key == _INSECURE_DEFAULT_API_KEY:
            raise ValueError("API_KEY must be explicitly set when APP_ENV is not 'local'")
        return self


settings = Settings()
