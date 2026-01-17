from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Booking API"
    api_key: str = "SECRET123"
    database_url: str = "sqlite:///./booking.db"

    class Config:
        extra = "ignore"


settings = Settings()
