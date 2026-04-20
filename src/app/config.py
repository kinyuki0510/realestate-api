from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore")

    jwt_secret: str
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60

    database_url: str
    anthropic_api_key: str

    def __init__(self, env_file: str = ".env.poc"):
        super().__init__(_env_file=env_file)
        print(self.model_dump())


@lru_cache
def get_settings(env_file: str = ".env.poc") -> Settings:
    return Settings(env_file)
