from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import computed_field
from urllib.parse import quote_plus
from functools import lru_cache

ENV_FILE = ".env"
ENCODING = "utf-8"


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding=ENCODING,
        extra="ignore"
    )

    postgres_user: str
    postgres_password: str
    postgres_db_name: str
    postgres_port: int

    @computed_field
    @property
    def database_url(self) -> str:
        user = quote_plus(self.postgres_user)
        password = quote_plus(self.postgres_password)

        return (
            f"postgresql://{user}:{password}"
            f"@postgres:{self.postgres_port}/{self.postgres_db_name}"
        )

@lru_cache
def get_settings() -> Settings:
    return Settings.model_validate({})