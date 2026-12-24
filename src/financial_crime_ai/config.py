from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="FINCRIME_", env_file=".env", extra="ignore")

    log_level: str = "INFO"
    min_transactions: int = 1
    max_rows_per_request: int = 10_000
    max_amount: float = 100_000


@lru_cache
def get_settings() -> Settings:
    return Settings()
