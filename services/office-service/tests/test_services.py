"""Tests for service management endpoints."""


def test_list_services(admin_client):
    response = admin_client.get("/services")

    assert response.status_code == 200
    assert response.get_json() == []


def test_get_service(admin_client):
    created = admin_client.post("/services", json={"name": "Consultation", "prefix": "C"})
    service_id = created.get_json()["id"]

    response = admin_client.get(f"/services/{service_id}")

    assert response.status_code == 200
    assert response.get_json() == {
        "id": service_id,
        "name": "Consultation",
        "prefix": "C",
        "avg_service_minutes": 5,
        "is_open": True,
    }


def test_get_unknown_service_returns_json_404(admin_client):
    response = admin_client.get("/services/99")

    assert response.status_code == 404
    assert response.get_json() == {"error": "not_found", "message": "Service not found."}


def test_create_service_with_defaults(admin_client):
    response = admin_client.post("/services", json={"name": "Consultation", "prefix": "C"})

    assert response.status_code == 201
    assert response.get_json() == {
        "id": 1,
        "name": "Consultation",
        "prefix": "C",
        "avg_service_minutes": 5,
        "is_open": True,
    }


def test_create_service_rejects_duplicate_name_or_prefix(admin_client):
    admin_client.post("/services", json={"name": "Consultation", "prefix": "C"})

    duplicate_name = admin_client.post("/services", json={"name": "Consultation", "prefix": "P"})
    duplicate_prefix = admin_client.post("/services", json={"name": "Pharmacy", "prefix": "C"})

    assert duplicate_name.status_code == 400
    assert "name already exists" in duplicate_name.get_json()["message"]
    assert duplicate_prefix.status_code == 400
    assert "prefix already exists" in duplicate_prefix.get_json()["message"]


def test_create_service_rejects_invalid_prefix(admin_client):
    response = admin_client.post("/services", json={"name": "Consultation", "prefix": "cc"})

    assert response.status_code == 400
    assert "one uppercase letter" in response.get_json()["message"]


def test_create_service_rejects_invalid_fields(admin_client):
    response = admin_client.post("/services", json={"name": " ", "prefix": "C"})

    assert response.status_code == 400
    assert "non-empty" in response.get_json()["message"]


def test_update_service(admin_client):
    created = admin_client.post("/services", json={"name": "Consultation", "prefix": "C"})
    service_id = created.get_json()["id"]

    response = admin_client.patch(
        f"/services/{service_id}",
        json={"name": "General Consultation", "avg_service_minutes": 12, "is_open": False},
    )

    assert response.status_code == 200
    assert response.get_json() == {
        "id": service_id,
        "name": "General Consultation",
        "prefix": "C",
        "avg_service_minutes": 12,
        "is_open": False,
    }


def test_update_unknown_service_returns_404(admin_client):
    response = admin_client.patch("/services/99", json={"is_open": False})

    assert response.status_code == 404
    assert response.get_json()["error"] == "not_found"


def test_update_service_rejects_duplicate_name(admin_client):
    admin_client.post("/services", json={"name": "Consultation", "prefix": "C"})
    pharmacy = admin_client.post("/services", json={"name": "Pharmacy", "prefix": "P"})
    pharmacy_id = pharmacy.get_json()["id"]

    response = admin_client.patch(f"/services/{pharmacy_id}", json={"name": "Consultation"})

    assert response.status_code == 400
    assert "name already exists" in response.get_json()["message"]
