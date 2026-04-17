# Demo 01 — Basic Flask + Dockerfile

## What this demonstrates

- Building a tiny Flask app image with a `Dockerfile`
- Running it with `docker run` and exposing a port

## Run

```powershell
docker build -t flask-basic .
docker run --rm -p 8000:8000 flask-basic
```

Endpoints:

- `GET /` -> hello JSON
- `GET /health` -> `{ "status": "ok" }`

