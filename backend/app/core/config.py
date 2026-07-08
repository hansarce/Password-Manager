from pydantic_settings import BaseSettings
from typing import ClassVar

class Settings(BaseSettings):
    DATABASE_URL: str

    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60


    ENCRYPTION_KEY: str

    class Config(): 
        env_file = ".env"
        case_sensitive = True

settings = Settings()