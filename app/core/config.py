from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Значение по умолчанию, чтобы скрипты (например, seed_*.py) работали без .env
    DATABASE_URL: str = "sqlite:///math-craft.db"
    SECRET_KEY: str = "change_me"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    model_config = {"env_file": ".env"}


settings = Settings()
