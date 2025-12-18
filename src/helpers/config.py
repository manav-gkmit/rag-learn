from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):

    GOOGLE_API_KEY: str
    EMBEDDING_MODEL: str
    GEN_MODEL: str

    PG_USER: str
    PG_PASSWORD: str
    PG_DB: str

    TASK_TYPE: str

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings():
    return Settings()  # type: ignore


settings = get_settings()
