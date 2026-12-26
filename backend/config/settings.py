from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = ".env"
ENCODING = "utf-8"

class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding=ENCODING,
        extra="ignore"
    )

    database_url: str
    storage_path: Path = Path("storage/uploads")
    llm_model: str

@lru_cache
def get_settings() -> Settings:
    return Settings.model_validate({})