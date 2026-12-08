"""Settings loaded from environment variables."""

import os


class Config:
    """Default configuration; environment variables can override each setting."""

    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///local.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET = os.environ.get("JWT_SECRET", "dev-only-change-me")
    PUBLIC_URL = os.environ.get("PUBLIC_URL", "http://localhost:8080")
    OFFICE_NAME = os.environ.get("OFFICE_NAME", "SmartQueue")
