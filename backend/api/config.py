from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    ASYNC_DB_URL: str = "sqlite+aiosqlite:///./file.db"
    SYNC_DB_URL: str = "sqlite:///./test.db"


settings = Settings()
