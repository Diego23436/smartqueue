# Office Service

This document describes the office-service components and API that are implemented so far. It will grow as more office-service features are added.

## What the service does today

Office-service stores and manages office services, such as Consultation or Pharmacy, and the counters assigned to them. It also exposes a health endpoint. The current services and counters endpoints do not require authentication.

The local development server listens on `http://localhost:5001`.

## Project structure

```text
services/office-service/
├── app/
│   ├── __init__.py       # Flask application factory and health/error handlers
│   ├── config.py         # Environment-based settings
│   ├── extensions.py     # Shared SQLAlchemy and Flask-Migrate instances
│   ├── models.py         # Service and Counter database models
│   └── routes.py         # Services and counters API routes
├── migrations/           # Alembic/Flask-Migrate configuration and revisions
├── tests/
│   ├── conftest.py       # In-memory SQLite app and client fixtures
│   ├── test_health.py
│   ├── test_services.py
│   └── test_counters.py
├── wsgi.py               # Flask/Gunicorn entry point
├── Makefile              # Install, format, lint, test, and run commands
├── requirements.txt
├── requirements-dev.txt
└── pyproject.toml        # Ruff, Black, and pytest settings
```

## Run locally

From Git Bash, enter the service directory and activate its virtual environment:

```bash
cd services/office-service
source .venv/Scripts/activate  # Windows Git Bash
# Linux/macOS: source .venv/bin/activate
make run
```

The development server runs on port `5001`. Check that it is responding:

```bash
curl http://localhost:5001/health
```

Response:

```json
{"status":"ok"}
```

The default database is `sqlite:///local.db`. The migrations folder is already initialized in the repository. To apply available migrations, run `flask --app wsgi db upgrade`. When changing models, generate a revision with `flask --app wsgi db migrate -m "describe the change"`, review the generated file in `migrations/versions/`, then apply it with `flask --app wsgi db upgrade`.

## API conventions

- Send and receive JSON for the services and counters endpoints.
- Successful create requests return `201 Created`; successful reads and updates return `200 OK`.
- Errors use this shape:

  ```json
  {"error":"invalid_request","message":"A service with that prefix already exists."}
  ```

- These endpoints currently have no authentication or role checks.

## Health

### `GET /health`

Returns `200 OK` when the Flask service is running:

```json
{"status":"ok"}
```

## Services API

A service has an integer `id`, a unique `name` of up to 80 characters, a unique one-character uppercase `prefix`, `avg_service_minutes` (default `5`), and `is_open` (default `true`).

### `GET /services`

List services ordered by name. An empty database returns `[]`.

Example response:

```json
[
  {
    "id": 1,
    "name": "Consultation",
    "prefix": "C",
    "avg_service_minutes": 5,
    "is_open": true
  }
]
```

### `GET /services/{id}`

Get one service. An unknown ID returns `404 Not Found` with the standard error object.

```bash
curl http://localhost:5001/services/1
```

### `POST /services`

Create a service. `name` and `prefix` are required; `avg_service_minutes` and `is_open` are optional.

```bash
curl -X POST http://localhost:5001/services \
  -H 'Content-Type: application/json' \
  -d '{"name":"Consultation","prefix":"C"}'
```

Returns `201 Created` with the new service. A duplicate name or prefix, invalid prefix, or invalid field returns `400 Bad Request` with a clear message.

### `PATCH /services/{id}`

Change a service's `name`, `avg_service_minutes`, or `is_open`. The prefix is not editable through this endpoint. Include at least one supported field.

```bash
curl -X PATCH http://localhost:5001/services/1 \
  -H 'Content-Type: application/json' \
  -d '{"avg_service_minutes":8,"is_open":false}'
```

Returns `200 OK` with the updated service, or `404 Not Found` if the ID does not exist.

## Counters API

A counter has an integer `id`, a `name` of up to 40 characters, a `service_id` referencing an existing service, and `is_active` (default `true`). Counter responses also include the related service's `service_name` and `service_prefix`.

### `GET /counters`

List counters ordered by ID. An empty database returns `[]`.

Example response:

```json
[
  {
    "id": 1,
    "name": "Counter 1",
    "service_id": 1,
    "service_name": "Consultation",
    "service_prefix": "C",
    "is_active": true
  }
]
```

### `GET /counters/{id}`

Get one counter, including its service name and prefix. An unknown ID returns `404 Not Found`.

```bash
curl http://localhost:5001/counters/1
```

### `POST /counters`

Create a counter. `name` and `service_id` are required; `is_active` is optional.

```bash
curl -X POST http://localhost:5001/counters \
  -H 'Content-Type: application/json' \
  -d '{"name":"Counter 1","service_id":1}'
```

Returns `201 Created` with the new counter. If `service_id` does not identify an existing service, the endpoint returns `400 Bad Request` with a clear message.

### `PATCH /counters/{id}`

Change a counter's `name`, `service_id`, or `is_active`. Include at least one supported field.

```bash
curl -X PATCH http://localhost:5001/counters/1 \
  -H 'Content-Type: application/json' \
  -d '{"is_active":false}'
```

Returns `200 OK` with the updated counter, or `404 Not Found` if the counter ID does not exist. An unknown replacement `service_id` returns `400 Bad Request`.

## Development checks

From `services/office-service` with the virtual environment active:

```bash
make format
make lint
make test
```

The tests use an in-memory SQLite database and do not change the local development database.
