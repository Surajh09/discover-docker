from __future__ import annotations

from typing import Any

from flask import Flask, jsonify, request

from .cache import create_redis_client, get_counter, incr_counter, wait_for_redis
from .db import create_db_engine, create_user, list_users, wait_for_db


def create_app() -> Flask:
    app = Flask(__name__)

    engine = create_db_engine()
    redis_client = create_redis_client()

    # Basic "wait until dependencies are reachable" for local demos.
    wait_for_db(engine, timeout_s=30)
    wait_for_redis(redis_client, timeout_s=30)

    app.extensions["db_engine"] = engine
    app.extensions["redis"] = redis_client

    @app.get("/health")
    def health():
        details: dict[str, Any] = {"status": "ok"}
        try:
            redis_client.ping()
            details["redis"] = "ok"
        except Exception as e:  # noqa: BLE001
            details["redis"] = f"error: {e}"
            details["status"] = "degraded"

        try:
            wait_for_db(engine, timeout_s=1)
            details["db"] = "ok"
        except Exception as e:  # noqa: BLE001
            details["db"] = f"error: {e}"
            details["status"] = "degraded"

        return jsonify(details)

    @app.get("/counter")
    def counter_get():
        return jsonify(counter=get_counter(redis_client))

    @app.post("/counter/incr")
    def counter_incr():
        return jsonify(counter=incr_counter(redis_client))

    @app.get("/users")
    def users_list():
        return jsonify(users=list_users(engine))

    @app.post("/users")
    def users_create():
        payload = request.get_json(silent=True) or {}
        name = str(payload.get("name", "")).strip()
        if not name:
            return jsonify(error="Field 'name' is required"), 400
        return jsonify(user=create_user(engine, name=name)), 201

    @app.get("/")
    def index():
        return jsonify(
            message="Flask + Redis + Postgres (docker compose) demo",
            endpoints=[
                "GET /health",
                "GET /counter",
                "POST /counter/incr",
                "GET /users",
                "POST /users",
            ],
        )

    return app

