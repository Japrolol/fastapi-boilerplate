# FastAPI Boilerplate

Monorepo boilerplate using Turborepo with:
- `apps/api`: FastAPI + dependency-injector + async SQLAlchemy + Alembic + ARQ
- `apps/web`: React + Vite + shadcn + React Query + Zod + Zustand + i18next + React Router
- `apps/reverse-proxy`: Caddy reverse proxy for `app.localhost`

## Local domains

Add to `/etc/hosts`:

```txt
127.0.0.1 app.localhost api.localhost docs.localhost
```

## Run infra services (no app build)

```bash
cp .env.example .env
docker compose --env-file .env up -d
```

Services:
- MinIO API: `http://localhost:9000`
- MinIO Console: `http://localhost:9001`

## Run deploy stack (builds api/web/proxy)

```bash
docker compose --env-file .env -f docker-compose.yml -f docker-compose.deploy.yml up --build -d
```

Endpoints:
- App: `http://app.localhost`
- API direct: `http://api.localhost`
- API docs: `http://docs.localhost`

## Realtime (Socket.IO)

- Backend Socket.IO ASGI app is mounted at `/api/ws`
- Frontend socket client path is `/api/ws/socket.io`
- Reverse proxy already forwards websocket traffic for `/api/ws*`

Frontend helpers:
- [socket.ts](/Users/jherma/PycharmProjects/fastapi-boilerplate/apps/web/src/ws/socket.ts)
- [useSocketConnection.ts](/Users/jherma/PycharmProjects/fastapi-boilerplate/apps/web/src/ws/useSocketConnection.ts)

## API setup (venv)

```bash
cd apps/api
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env
alembic -c src/db/alembic.ini upgrade head
fastapi dev main.py --host 0.0.0.0 --port 8000
```

## Generate frontend client from OpenAPI

```bash
pnpm generate:client
```

This runs:
1. `apps/api/scripts/generate_openapi.py` -> `apps/api/api-schema.json`
2. `swagger-typescript-api` -> `apps/web/src/app/api/generated-api.ts`
