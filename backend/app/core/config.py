import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parents[2] / ".env"  
load_dotenv(dotenv_path=env_path)

class Settings(BaseSettings):
    APP_ENV: str = "development"
    SECRET_KEY: str
    LOG_LEVEL: str = "INFO"
    TEST_DATABASE_URL: str

    class Config:
        env_file = ".env"

settings = Settings()
