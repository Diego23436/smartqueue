# Office Service

This document describes the office-service components and API implemented so far. It will be expanded as more features are added.

## Current capabilities

Office-service manages office services (such as Consultation and Pharmacy), counters, and staff accounts. It provides JWT login, role checks, and CLI commands to create an administrator and seed demo data. The local development server listens on `http://localhost:5001`.

## Project structure

```text
services/office-service/
├── app/
│   ├── __init__.py       # App factory, health/error handlers, CLI commands
│   ├── auth.py           # JWT bearer-token and role decorator
│   ├── config.py         # Environment-based settings
│   ├── extensions.py     # SQLAlchemy and Flask-Migrate instances
│   ├── models.py         # Service, Counter, and User database models
│   └── routes.py         # Login, services, counters, and users API
├── migrations/           # Alembic configuration and schema revisions
├── tests/                # API, auth, model, and CLI tests
├── wsgi.py               # Flask/Gunicorn entry point
├── Makefile              # Install, format, lint, test, and run commands
├── requirements.txt
├── requirements-dev.txt
└── pyproject.toml        # Ruff, Black, and pytest settings
```

## Run locally

From Git Bash:

```bash
cd services/office-service
python -m venv .venv
source .venv/Scripts/activate  # Windows Git Bash
# Linux/macOS: source .venv/bin/activate
make install
```

Use Python 3.12 (`py -3.12 -m venv .venv` if several versions are installed). After setup, start the service:

```bash
make run
```

The development server listens on port `5001`. Check it in another terminal with `curl http://localhost:5001/health`; the response is `{"status":"ok"}`.

## Configuration and migrations

| Variable | Default | Purpose |
|---|---|---|
| `DATABASE_URL` | `sqlite:///local.db` | Database connection string |
| `JWT_SECRET` | `dev-only-change-me` | HS256 signing key; set a private value outside local development |
| `PUBLIC_URL` | `http://localhost:8080` | Public URL used by later office features |
| `OFFICE_NAME` | `SmartQueue` | Office name used by later office features |
| `ADMIN_EMAIL` | unset | Email used by `create-admin` |
| `ADMIN_PASSWORD` | unset | Password used by `create-admin` |
| `DEMO_AGENT_PASSWORD` | `agent123` | Password assigned to demo agents by `seed-demo` |

The migrations folder is initialized in the repository. Apply revisions with `flask --app wsgi db upgrade`. After changing a model, generate a revision, review it in `migrations/versions/`, then apply it:

```bash
flask --app wsgi db migrate -m "describe the change"
flask --app wsgi db upgrade
```

## API conventions

- The local base URL is `http://localhost:5001`.
- Send JSON bodies with `Content-Type: application/json`.
- Errors use `{"error":"code","message":"Readable explanation."}`.
- Health and service/counter reads are public. Creating or changing services/counters and all `/users` operations require an `ADMIN` bearer token.
- Login returns a JWT. Send it as `Authorization: Bearer <token>` to protected endpoints.
- Passwords are stored as Werkzeug password hashes and are never included in API responses.

## Authentication API

### `POST /auth/login`

Request: `{"email":"admin@smartqueue.local","password":"your-password"}`

Success returns `200`:

```json
{"token":"<jwt>","role":"ADMIN","full_name":"Administrator"}
```

The JWT uses HS256 and expires after eight hours. It contains `sub`, `role`, `name`, and `exp` claims. Wrong credentials and disabled accounts both return `401` with the same general message.

## Services API

A service has `id`, unique `name` (up to 80 characters), unique one-letter uppercase `prefix`, `avg_service_minutes` (default `5`), and `is_open` (default `true`).

### `GET /services` and `GET /services/{id}`

List services (ordered by name) or get one service. Unknown IDs return `404`.

```bash
curl http://localhost:5001/services
curl http://localhost:5001/services/1
```

Example service object:

```json
{"id":1,"name":"Consultation","prefix":"C","avg_service_minutes":5,"is_open":true}
```

### `POST /services` (ADMIN)

`name` and `prefix` are required; average time and open state are optional. Returns `201`. Duplicate names/prefixes and invalid values return `400` with a clear message.

```bash
curl -X POST http://localhost:5001/services \
  -H 'Authorization: Bearer <jwt>' \
  -H 'Content-Type: application/json' \
  -d '{"name":"Consultation","prefix":"C"}'
```

### `PATCH /services/{id}` (ADMIN)

Change `name`, `avg_service_minutes`, or `is_open`; the prefix is not editable. Send at least one supported field. Returns `200`; an unknown ID returns `404`.

```bash
curl -X PATCH http://localhost:5001/services/1 \
  -H 'Authorization: Bearer <jwt>' \
  -H 'Content-Type: application/json' \
  -d '{"avg_service_minutes":8,"is_open":false}'
```

## Counters API

A counter has `id`, `name` (up to 40 characters), `service_id`, and `is_active` (default `true`). Responses also include `service_name` and `service_prefix`.

### `GET /counters` and `GET /counters/{id}`

List counters (ordered by ID) or get one counter. Reads are public; an unknown ID returns `404`.

```bash
curl http://localhost:5001/counters
curl http://localhost:5001/counters/1
```

### `POST /counters` (ADMIN)

`name` and `service_id` are required; `is_active` is optional. The referenced service must exist. Returns `201`; an unknown service ID returns `400`.

```bash
curl -X POST http://localhost:5001/counters \
  -H 'Authorization: Bearer <jwt>' \
  -H 'Content-Type: application/json' \
  -d '{"name":"Counter 1","service_id":1}'
```

### `PATCH /counters/{id}` (ADMIN)

Change `name`, `service_id`, or `is_active`. Send at least one supported field. Returns `200`; an unknown counter returns `404`, and an unknown service returns `400`.

```bash
curl -X PATCH http://localhost:5001/counters/1 \
  -H 'Authorization: Bearer <jwt>' \
  -H 'Content-Type: application/json' \
  -d '{"is_active":false}'
```

## User administration API (ADMIN)

User objects contain `id`, `full_name`, `email`, `role`, and `is_active`; they never include `password` or `password_hash`.

### `GET /users`

List users:

```bash
curl http://localhost:5001/users -H 'Authorization: Bearer <jwt>'
```

### `POST /users`

Create an account with `full_name`, `email`, `password`, and `role` (`AGENT` or `ADMIN`). `is_active` is optional and defaults to `true`. The response omits password fields.

```bash
curl -X POST http://localhost:5001/users \
  -H 'Authorization: Bearer <jwt>' \
  -H 'Content-Type: application/json' \
  -d '{"full_name":"Alex Agent","email":"alex@example.com","password":"temporary-pass","role":"AGENT"}'
```

### `PATCH /users/{id}`

Change `full_name`, `email`, `password`, `role`, or `is_active`. An administrator cannot disable their own account; that request returns `400`.

```bash
curl -X PATCH http://localhost:5001/users/2 \
  -H 'Authorization: Bearer <jwt>' \
  -H 'Content-Type: application/json' \
  -d '{"is_active":false}'
```

## CLI commands

Apply migrations before running these commands.

Create the first admin (idempotent):

```bash
ADMIN_EMAIL=admin@smartqueue.local ADMIN_PASSWORD=admin123 flask --app wsgi create-admin
```

Seed four services, five counters, and two agents (idempotent):

```bash
flask --app wsgi seed-demo
```

Demo agent emails are `agent1@smartqueue.local` and `agent2@smartqueue.local`. Their default password is `agent123`; set `DEMO_AGENT_PASSWORD` to use another value. These are local demo credentials.

## Development checks

With the virtual environment active, from `services/office-service`:

```bash
make format
make lint
make test
```

Tests use in-memory SQLite and do not change the local development database.
