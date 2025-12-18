from pydantic_settings import BaseSettings

class Settings(BaseSettings):
        DATABASE_URL: str = "sqlite+aiosqlite:///./test.db"
        SECRET_KEY:str="vivatestpython01"
        ALGORITHM: str = "HS256"
        ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
        REFRESH_TOKEN_EXPIRE_DAYS:int = 7

        class Config:
             env_file = ".env"
             extra = "allow"


settings = Settings()