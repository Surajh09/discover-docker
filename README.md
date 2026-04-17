# Docker Demo (Flask)

This workspace contains **two** self-contained demos:

- `01-basic-flask/`: minimal Flask app + **single** `Dockerfile`
- `02-flask-redis-postgres-compose/`: Flask app + **Redis + Postgres** using **Docker Compose**

## 01 — Basic Flask + Dockerfile

From `01-basic-flask/`:

```powershell
docker build -t flask-basic .
docker run --rm -p 8000:8000 flask-basic
```

Open `http://localhost:8000`.

## 02 — Flask + Redis + Postgres (Docker Compose)

From `02-flask-redis-postgres-compose/`:

```powershell
docker compose up --build
```

Try:

- `GET http://localhost:8000/health`
- `POST http://localhost:8000/users` with JSON: `{"name":"Suraj"}`
- `GET http://localhost:8000/users`
- `POST http://localhost:8000/counter/incr`
- `GET http://localhost:8000/counter`

To stop:

```powershell
docker compose down
```

