"""HTTP routes for office-service."""

import re

from flask import Blueprint, abort, request
from sqlalchemy.exc import IntegrityError

from .extensions import db
from .models import Counter, Service

bp = Blueprint("office", __name__)

_PREFIX_PATTERN = re.compile(r"[A-Z]")


def _error(message, status=400, code="invalid_request"):
    return {"error": code, "message": message}, status


def _json_body():
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        return None, _error("Request body must be a JSON object.")
    return body, None


def _service_json(service):
    return {
        "id": service.id,
        "name": service.name,
        "prefix": service.prefix,
        "avg_service_minutes": service.avg_service_minutes,
        "is_open": service.is_open,
    }


def _counter_json(counter):
    return {
        "id": counter.id,
        "name": counter.name,
        "service_id": counter.service_id,
        "service_name": counter.service.name,
        "service_prefix": counter.service.prefix,
        "is_active": counter.is_active,
    }


def _valid_name(value, maximum, field):
    if not isinstance(value, str) or not value.strip():
        return f"{field} must be a non-empty string."
    if len(value.strip()) > maximum:
        return f"{field} must be {maximum} characters or fewer."
    return None


def _validate_service_fields(body, creating=False):
    allowed = {"name", "prefix", "avg_service_minutes", "is_open"}
    if not creating:
        allowed = {"name", "avg_service_minutes", "is_open"}
    unknown = set(body) - allowed
    if unknown:
        return f"Unsupported field(s): {', '.join(sorted(unknown))}."
    if creating and not {"name", "prefix"}.issubset(body):
        return "name and prefix are required."

    if "name" in body:
        error = _valid_name(body["name"], 80, "name")
        if error:
            return error
        name = body["name"].strip()
        query = Service.query.filter(db.func.lower(Service.name) == name.lower())
        if creating:
            duplicate = query.first()
        else:
            duplicate = query.filter(Service.id != request.view_args["service_id"]).first()
        if duplicate:
            return "A service with that name already exists."

    if "prefix" in body:
        prefix = body["prefix"]
        if not isinstance(prefix, str) or _PREFIX_PATTERN.fullmatch(prefix) is None:
            return "prefix must be exactly one uppercase letter (A-Z)."
        if Service.query.filter_by(prefix=prefix).first():
            return "A service with that prefix already exists."

    if "avg_service_minutes" in body:
        minutes = body["avg_service_minutes"]
        if isinstance(minutes, bool) or not isinstance(minutes, int) or minutes < 1:
            return "avg_service_minutes must be a positive integer."

    if "is_open" in body and not isinstance(body["is_open"], bool):
        return "is_open must be true or false."
    return None


@bp.get("/services")
def list_services():
    services = Service.query.order_by(Service.name).all()
    return [_service_json(service) for service in services]


@bp.get("/services/<int:service_id>")
def get_service(service_id):
    service = db.session.get(Service, service_id)
    if service is None:
        abort(404, description="Service not found.")
    return _service_json(service)


@bp.post("/services")
def create_service():
    body, error = _json_body()
    if error:
        return error
    error = _validate_service_fields(body, creating=True)
    if error:
        return _error(error)

    service = Service(
        name=body["name"].strip(),
        prefix=body["prefix"],
        avg_service_minutes=body.get("avg_service_minutes", 5),
        is_open=body.get("is_open", True),
    )
    db.session.add(service)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return _error("A service with that name or prefix already exists.")
    return _service_json(service), 201


@bp.patch("/services/<int:service_id>")
def update_service(service_id):
    service = db.session.get(Service, service_id)
    if service is None:
        abort(404, description="Service not found.")
    body, error = _json_body()
    if error:
        return error
    if not body:
        return _error("At least one field must be provided.")
    error = _validate_service_fields(body)
    if error:
        return _error(error)

    for field in ("name", "avg_service_minutes", "is_open"):
        if field in body:
            value = body[field]
            setattr(service, field, value.strip() if field == "name" else value)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return _error("A service with that name already exists.")
    return _service_json(service)


def _validate_counter_fields(body, creating=False):
    allowed = {"name", "service_id", "is_active"}
    unknown = set(body) - allowed
    if unknown:
        return f"Unsupported field(s): {', '.join(sorted(unknown))}."
    if creating and not {"name", "service_id"}.issubset(body):
        return "name and service_id are required."
    if "name" in body:
        error = _valid_name(body["name"], 40, "name")
        if error:
            return error
    if "service_id" in body:
        service_id = body["service_id"]
        if isinstance(service_id, bool) or not isinstance(service_id, int):
            return "service_id must be an integer."
        if db.session.get(Service, service_id) is None:
            return "Service not found for service_id."
    if "is_active" in body and not isinstance(body["is_active"], bool):
        return "is_active must be true or false."
    return None


@bp.get("/counters")
def list_counters():
    counters = Counter.query.order_by(Counter.id).all()
    return [_counter_json(counter) for counter in counters]


@bp.get("/counters/<int:counter_id>")
def get_counter(counter_id):
    counter = db.session.get(Counter, counter_id)
    if counter is None:
        abort(404, description="Counter not found.")
    return _counter_json(counter)


@bp.post("/counters")
def create_counter():
    body, error = _json_body()
    if error:
        return error
    error = _validate_counter_fields(body, creating=True)
    if error:
        return _error(error)
    counter = Counter(
        name=body["name"].strip(),
        service_id=body["service_id"],
        is_active=body.get("is_active", True),
    )
    db.session.add(counter)
    db.session.commit()
    return _counter_json(counter), 201


@bp.patch("/counters/<int:counter_id>")
def update_counter(counter_id):
    counter = db.session.get(Counter, counter_id)
    if counter is None:
        abort(404, description="Counter not found.")
    body, error = _json_body()
    if error:
        return error
    if not body:
        return _error("At least one field must be provided.")
    error = _validate_counter_fields(body)
    if error:
        return _error(error)
    for field in ("name", "service_id", "is_active"):
        if field in body:
            value = body[field]
            setattr(counter, field, value.strip() if field == "name" else value)
    db.session.commit()
    return _counter_json(counter)
