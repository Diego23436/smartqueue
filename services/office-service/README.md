# office-service

The SmartQueue service that manages office settings, services, counters, and staff. It runs on port **5001**.

## Install

From `services/office-service` in Git Bash:

```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows Git Bash
# On Linux or macOS, use: source .venv/bin/activate
make install
```

Use Python 3.12 (`py -3.12 -m venv .venv` if several versions are installed).

## Settings

| Variable | Default | Purpose |
|---|---|---|
| `DATABASE_URL` | `sqlite:///local.db` | Database connection string |
| `JWT_SECRET` | `dev-only-change-me` | Secret used to sign and verify tokens |
| `PUBLIC_URL` | `http://localhost:8080` | Public URL of the SmartQueue frontend |
| `OFFICE_NAME` | `SmartQueue` | Name shown to visitors |

## Initialize migrations

```bash
flask --app wsgi db init
```

## Run

```bash
make run
```

Then, in another terminal:

```bash
curl http://localhost:5001/health
```

The health endpoint returns `{"status":"ok"}`.

## Lint and test

```bash
make format
make lint
make test
```
