from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
    app_name: str = "AWS EKS AI Ops Engine"
    app_env: str = "local"
    log_level: str = "INFO"
    api_prefix: str = "/api/v1"
    aws_region: str = "ap-southeast-1"
    aws_profile: str | None = None
    bedrock_model_id: str = ""
    bedrock_max_tokens: int = 1200
    bedrock_temperature: float = 0.2
    bedrock_timeout_seconds: int = 30
    bedrock_max_attempts: int = 2
    max_evidence_items: int = 20
    max_evidence_chars: int = 12000

@lru_cache
def get_settings() -> Settings:
    return Settings()
