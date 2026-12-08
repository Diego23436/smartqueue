"""WSGI entry point for Flask and Gunicorn."""

from app import create_app

app = create_app()
