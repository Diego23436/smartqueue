# ticket-service

The SmartQueue service that manages tickets and the queue. It runs on port **5002**.

## Install

In Git Bash, from `services/ticket-service`:

```bash
python -m venv .venv && \
source .venv/Scripts/activate && \
make install
```

Use Python 3.12 (`py -3.12 -m venv .venv` if several versions are installed).

## Settings

| Variable       | Default                  | What it is                     |
|----------------|--------------------------|--------------------------------|
| `DATABASE_URL` | `sqlite:///local.db`     | Database connection string     |
| `JWT_SECRET`   | `dev-only-change-me`     | Secret used to check tokens    |
| `OFFICE_URL`   | `http://localhost:5001`  | Address of office-service      |
| `NOTIFY_URL`   | empty                    | Address of the notify service  |

## Run

```bash
make run
```

Then, in a second terminal:

```bash
curl http://localhost:5002/health
```

It answers `{"status": "ok"}`.

## Test and lint

```bash
make format   # format the code with black
make lint     # ruff + black --check
make test     # pytest with coverage (must be at least 80%)
```
