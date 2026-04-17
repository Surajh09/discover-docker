import os
import time
from typing import Any

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


def get_database_url() -> str:
    return os.getenv("DATABASE_URL", "postgresql://demo:demo@db:5432/demo")


def create_db_engine() -> Engine:
    return create_engine(
        get_database_url(),
        pool_pre_ping=True,
        future=True,
    )


def init_schema(engine: Engine) -> None:
    with engine.begin() as conn:
        conn.execute(
            text(
                """
                CREATE TABLE IF NOT EXISTS users (
                  id SERIAL PRIMARY KEY,
                  name TEXT NOT NULL,
                  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
                )
                """
            )
        )


def wait_for_db(engine: Engine, timeout_s: int = 30) -> None:
    deadline = time.time() + timeout_s
    last_error: Any = None
    while time.time() < deadline:
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            init_schema(engine)
            return
        except Exception as e:  # noqa: BLE001
            last_error = e
            time.sleep(1)
    raise RuntimeError(f"Database not ready after {timeout_s}s: {last_error}")


def list_users(engine: Engine) -> list[dict[str, Any]]:
    with engine.connect() as conn:
        rows = conn.execute(
            text("SELECT id, name, created_at FROM users ORDER BY id ASC")
        ).mappings()
        return [dict(r) for r in rows]


def create_user(engine: Engine, name: str) -> dict[str, Any]:
    with engine.begin() as conn:
        row = (
            conn.execute(
                text(
                    "INSERT INTO users (name) VALUES (:name) "
                    "RETURNING id, name, created_at"
                ),
                {"name": name},
            )
            .mappings()
            .one()
        )
        return dict(row)

