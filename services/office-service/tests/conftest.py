"""Shared pytest fixtures."""

import pytest
from werkzeug.security import generate_password_hash

from app import create_app
from app.config import Config
from app.extensions import db
from app.models import User


class TestConfig(Config):
    """Configuration for tests: in-memory SQLite database."""

    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite://"
    JWT_SECRET = "test-secret-for-office-service-tests-32-bytes"


@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()
        db.engine.dispose()


@pytest.fixture
def client(app):
    return app.test_client()


def _authenticated_client(app, role, email):
    with app.app_context():
        user = User(
            full_name=f"Test {role.title()}",
            email=email,
            password_hash=generate_password_hash("test-password"),
            role=role,
        )
        db.session.add(user)
        db.session.commit()

    client = app.test_client()
    response = client.post("/auth/login", json={"email": email, "password": "test-password"})
    client.environ_base["HTTP_AUTHORIZATION"] = f"Bearer {response.get_json()['token']}"
    return client


@pytest.fixture
def admin_client(app):
    return _authenticated_client(app, "ADMIN", "admin@test.local")


@pytest.fixture
def agent_client(app):
    return _authenticated_client(app, "AGENT", "agent@test.local")
