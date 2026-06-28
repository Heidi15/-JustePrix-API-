# app/core/config.py
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "JustePrix API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    DATABASE_URL: str = "postgresql://user:password@db:5432/justeprix"

    SECRET_KEY: str = "change-me-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    REDIS_URL: str = "redis://redis:6379"

    # Durée de la phase d'enchères en secondes
    BID_DURATION_SECONDS: int = 30

    # Points attribués
    POINTS_WIN: int = 100       # Gagnant (plus proche sans dépasser)
    POINTS_CLOSE: int = 50      # Moins de 5% d'écart
    POINTS_PARTICIPATE: int = 10  # Participation

    class Config:
        env_file = ".env"


settings = Settings()
