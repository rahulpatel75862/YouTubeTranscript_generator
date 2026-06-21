from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    GEMINI_API_KEY: str

    BASE_URL: str

    MODEL_NAME: str = "gemini-2.5-flash"

    TEMPERATURE: float = 0.8

    MAX_TOKENS: int = 4000

    REQUEST_TIMEOUT: int = 60

    class Config():
        env_file = ".env"




settings = Settings()