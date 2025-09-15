from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Настройки приложения загружаются из переменных среды или файла .env"""
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/postgres"

    class Config:
        env_file = ".env"


settings = Settings()
