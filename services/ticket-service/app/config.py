"""Settings for ticket-service, read from environment variables."""

import os


class Config:
    """Default configuration. Every value can be overridden with an environment variable."""

    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///local.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET = os.environ.get("JWT_SECRET", "dev-only-change-me")
    OFFICE_URL = os.environ.get("OFFICE_URL", "http://localhost:5001")
    NOTIFY_URL = os.environ.get("NOTIFY_URL", "")
