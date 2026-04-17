# Demo 02 — Flask + Redis + Postgres (Docker Compose)

## What this demonstrates

- Multi-container dev setup with `docker compose`
- Flask talking to:
  - **Redis** for a counter
  - **Postgres** for a simple `users` table
- Service healthchecks + `depends_on` conditions

## Run

```powershell
docker compose up --build
```

App runs on `http://localhost:8000`.

## Quick test

```powershell
curl http://localhost:8000/health
curl -X POST http://localhost:8000/counter/incr
curl http://localhost:8000/counter
curl -H "Content-Type: application/json" -d "{\"name\":\"Suraj\"}" http://localhost:8000/users
curl http://localhost:8000/users
```

## Stop / cleanup

```powershell
docker compose down
```

To also delete the Postgres data volume:

```powershell
docker compose down -v
```

