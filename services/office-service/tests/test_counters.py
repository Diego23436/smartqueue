"""Tests for counter management endpoints."""


def _create_service(admin_client):
    response = admin_client.post("/services", json={"name": "Consultation", "prefix": "C"})
    return response.get_json()["id"]


def test_list_counters(admin_client):
    response = admin_client.get("/counters")

    assert response.status_code == 200
    assert response.get_json() == []


def test_get_counter(admin_client):
    service_id = _create_service(admin_client)
    created = admin_client.post("/counters", json={"name": "Counter 1", "service_id": service_id})
    counter_id = created.get_json()["id"]

    response = admin_client.get(f"/counters/{counter_id}")

    assert response.status_code == 200
    assert response.get_json() == {
        "id": counter_id,
        "name": "Counter 1",
        "service_id": service_id,
        "service_name": "Consultation",
        "service_prefix": "C",
        "is_active": True,
    }


def test_get_unknown_counter_returns_json_404(admin_client):
    response = admin_client.get("/counters/99")

    assert response.status_code == 404
    assert response.get_json() == {"error": "not_found", "message": "Counter not found."}


def test_create_counter(admin_client):
    service_id = _create_service(admin_client)

    response = admin_client.post("/counters", json={"name": "Counter 1", "service_id": service_id})

    assert response.status_code == 201
    assert response.get_json() == {
        "id": 1,
        "name": "Counter 1",
        "service_id": service_id,
        "service_name": "Consultation",
        "service_prefix": "C",
        "is_active": True,
    }


def test_create_counter_rejects_unknown_service(admin_client):
    response = admin_client.post("/counters", json={"name": "Counter 1", "service_id": 99})

    assert response.status_code == 400
    assert "Service not found" in response.get_json()["message"]


def test_create_counter_rejects_missing_fields(admin_client):
    response = admin_client.post("/counters", json={"name": "Counter 1"})

    assert response.status_code == 400
    assert "service_id are required" in response.get_json()["message"]


def test_update_counter(admin_client):
    service_id = _create_service(admin_client)
    another_service = admin_client.post("/services", json={"name": "Pharmacy", "prefix": "P"})
    another_service_id = another_service.get_json()["id"]
    created = admin_client.post("/counters", json={"name": "Counter 1", "service_id": service_id})
    counter_id = created.get_json()["id"]

    response = admin_client.patch(
        f"/counters/{counter_id}",
        json={"name": "Counter 2", "service_id": another_service_id, "is_active": False},
    )

    assert response.status_code == 200
    assert response.get_json() == {
        "id": counter_id,
        "name": "Counter 2",
        "service_id": another_service_id,
        "service_name": "Pharmacy",
        "service_prefix": "P",
        "is_active": False,
    }


def test_update_counter_rejects_unknown_service(admin_client):
    service_id = _create_service(admin_client)
    created = admin_client.post("/counters", json={"name": "Counter 1", "service_id": service_id})
    counter_id = created.get_json()["id"]

    response = admin_client.patch(f"/counters/{counter_id}", json={"service_id": 99})

    assert response.status_code == 400
    assert "Service not found" in response.get_json()["message"]


def test_update_unknown_counter_returns_404(admin_client):
    response = admin_client.patch("/counters/99", json={"is_active": False})

    assert response.status_code == 404
    assert response.get_json()["error"] == "not_found"
