from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    PROJECT_NAME: str = "Smart Exam Seating Allocation System"

    DATABASE_URL: str = "sqlite:///./exam_system.db"

    SECRET_KEY: str = "smart_exam_secret_key"

    ALGORITHM: str = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30


settings = Settings()