from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    storage_file: str = "expenses.json"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
