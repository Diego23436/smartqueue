"""ticket-service application factory."""

import logging

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

from .config import Config
from .extensions import db, migrate
from .routes import bp

logger = logging.getLogger("ticket-service")


def create_app(config=Config):
    """Create and configure the Flask application."""
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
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

    @app.after_request
    def access_log(response):
        logger.info("%s %s %s", request.method, request.path, response.status_code)
        return response

    return app
