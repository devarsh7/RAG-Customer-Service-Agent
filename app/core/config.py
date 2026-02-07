from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENAI_API_KEY: str | None = None
    PINECONE_API_KEY: str | None = None
    PINECONE_ENV: str | None = None

    ENVIRONMENT: str = "local"

    class Config:
        env_file = ".env"

settings = Settings()
