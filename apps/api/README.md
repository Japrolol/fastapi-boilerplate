# API

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env
```

## Run

```bash
fastapi dev main.py --host 0.0.0.0 --port 8000
```

## Migrations

```bash
alembic -c src/db/alembic.ini upgrade head
```

## OpenAPI schema

```bash
python scripts/generate_openapi.py
```

Generates `apps/api/api-schema.json` for frontend client generation.

## ARQ worker

```bash
arq src.app.workers.worker.WorkerSettings
```
