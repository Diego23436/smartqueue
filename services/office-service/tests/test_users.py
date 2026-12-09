"""Tests for login, user administration, and role protection."""

from datetime import UTC, datetime

import jwt
from werkzeug.security import check_password_hash, generate_password_hash

from app.extensions import db
from app.models import Counter, Service, User


def _add_user(app, email="admin@test.local", role="ADMIN", is_active=True):
    with app.app_context():
        user = User(
            full_name="Test User",
            email=email,
            password_hash=generate_password_hash("correct-password"),
            role=role,
            is_active=is_active,
        )
        db.session.add(user)
        db.session.commit()
        return user.id


def _assert_no_password_fields(value):
    if isinstance(value, dict):
        assert "password" not in value
        assert "password_hash" not in value
        for nested in value.values():
            _assert_no_password_fields(nested)
    elif isinstance(value, list):
        for nested in value:
            _assert_no_password_fields(nested)


def test_login_returns_eight_hour_admin_token_and_no_password_fields(client, app):
    _add_user(app)

    response = client.post(
        "/auth/login", json={"email": "ADMIN@test.local", "password": "correct-password"}
    )

    assert response.status_code == 200
    body = response.get_json()
    assert set(body) == {"token", "role", "full_name"}
    assert body["role"] == "ADMIN"
    assert body["full_name"] == "Test User"
    claims = jwt.decode(body["token"], app.config["JWT_SECRET"], algorithms=["HS256"])
    assert claims["sub"] == "1"
    assert claims["role"] == "ADMIN"
    assert claims["name"] == "Test User"
    assert 7 * 60 * 60 < claims["exp"] - datetime.now(UTC).timestamp() <= 8 * 60 * 60
    _assert_no_password_fields(body)


def test_login_wrong_password_returns_401(client, app):
    _add_user(app)

    response = client.post(
        "/auth/login", json={"email": "admin@test.local", "password": "wrong-password"}
    )

    assert response.status_code == 401
    assert response.get_json() == {
        "error": "invalid_credentials",
        "message": "Invalid email or password.",
    }
    _assert_no_password_fields(response.get_json())


def test_login_disabled_user_has_same_generic_401(client, app):
    _add_user(app, is_active=False)

    response = client.post(
        "/auth/login", json={"email": "admin@test.local", "password": "correct-password"}
    )

    assert response.status_code == 401
    assert response.get_json() == {
        "error": "invalid_credentials",
        "message": "Invalid email or password.",
    }


def test_service_write_requires_admin_role(client, agent_client, admin_client):
    payload = {"name": "Consultation", "prefix": "C"}

    anonymous_response = client.post("/services", json=payload)
    agent_response = agent_client.post("/services", json=payload)
    admin_response = admin_client.post("/services", json=payload)

    assert anonymous_response.status_code == 401
    assert agent_response.status_code == 403
    assert admin_response.status_code == 201
    _assert_no_password_fields(anonymous_response.get_json())
    _assert_no_password_fields(agent_response.get_json())
    _assert_no_password_fields(admin_response.get_json())


def test_counter_write_requires_admin_role(client, agent_client, admin_client):
    service = admin_client.post("/services", json={"name": "Consultation", "prefix": "C"})
    payload = {"name": "Counter 1", "service_id": service.get_json()["id"]}

    anonymous_response = client.post("/counters", json=payload)
    agent_response = agent_client.post("/counters", json=payload)
    admin_response = admin_client.post("/counters", json=payload)

    assert anonymous_response.status_code == 401
    assert agent_response.status_code == 403
    assert admin_response.status_code == 201


def test_user_management_requires_admin(client, admin_client):
    assert client.get("/users").status_code == 401
    assert admin_client.get("/users").status_code == 200


def test_admin_can_create_and_update_user_without_returning_password(admin_client, app):
    created = admin_client.post(
        "/users",
        json={
            "full_name": "New Agent",
            "email": "new.agent@test.local",
            "password": "initial-password",
            "role": "AGENT",
        },
    )

    assert created.status_code == 201
    created_body = created.get_json()
    _assert_no_password_fields(created_body)
    assert set(created_body) == {"id", "full_name", "email", "role", "is_active"}
    with app.app_context():
        user = db.session.get(User, created_body["id"])
        assert check_password_hash(user.password_hash, "initial-password")

    updated = admin_client.patch(
        f"/users/{created_body['id']}",
        json={"full_name": "Updated Agent", "password": "new-password"},
    )

    assert updated.status_code == 200
    assert updated.get_json()["full_name"] == "Updated Agent"
    _assert_no_password_fields(updated.get_json())
    with app.app_context():
        user = db.session.get(User, created_body["id"])
        assert check_password_hash(user.password_hash, "new-password")

    listed = admin_client.get("/users")
    assert listed.status_code == 200
    _assert_no_password_fields(listed.get_json())


def test_admin_cannot_disable_own_account(admin_client, app):
    with app.app_context():
        admin_id = User.query.filter_by(email="admin@test.local").one().id

    response = admin_client.patch(f"/users/{admin_id}", json={"is_active": False})

    assert response.status_code == 400
    assert "cannot disable their own account" in response.get_json()["message"]


def test_create_admin_cli_is_idempotent(app, monkeypatch):
    monkeypatch.setenv("ADMIN_EMAIL", "admin@smartqueue.local")
    monkeypatch.setenv("ADMIN_PASSWORD", "admin123")
    runner = app.test_cli_runner()

    first = runner.invoke(args=["create-admin"])
    second = runner.invoke(args=["create-admin"])

    assert first.exit_code == 0
    assert "Created admin account" in first.output
    assert second.exit_code == 0
    assert "already exists" in second.output
    with app.app_context():
        user = User.query.filter_by(email="admin@smartqueue.local").one()
        assert user.role == "ADMIN"
        assert check_password_hash(user.password_hash, "admin123")


def test_seed_demo_cli_creates_expected_data_idempotently(app):
    runner = app.test_cli_runner()

    first = runner.invoke(args=["seed-demo"])
    second = runner.invoke(args=["seed-demo"])

    assert first.exit_code == 0, first.output
    assert second.exit_code == 0, second.output
    with app.app_context():
        assert Service.query.count() == 4
        assert Counter.query.count() == 5
        assert User.query.filter_by(role="AGENT").count() == 2
        assert check_password_hash(
            User.query.filter_by(email="agent1@smartqueue.local").one().password_hash,
            "agent123",
        )


def test_unknown_user_update_returns_404(admin_client):
    response = admin_client.patch("/users/999", json={"full_name": "Nobody"})

    assert response.status_code == 404
    assert response.get_json()["error"] == "not_found"
