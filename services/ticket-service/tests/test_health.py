"""Tests for the health check and the JSON error handler."""


def test_health_returns_ok(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_unknown_url_returns_json_404(client):
    response = client.get("/this-route-does-not-exist")

    assert response.status_code == 404
    body = response.get_json()
    assert set(body) == {"error", "message"}
    assert body["error"] == "not_found"
