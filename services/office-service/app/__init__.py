"""office-service application factory."""

from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException

from . import models  # noqa: F401  # Register models for Flask-Migrate.
from .config import Config
from .extensions import db, migrate
from .routes import bp


def create_app(config=Config):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config)

    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(bp)

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.errorhandler(HTTPException)
    def handle_http_error(error):
        code = error.name.lower().replace(" ", "_")
        response = jsonify({"error": code, "message": error.description})
        return response, error.code

    return app
