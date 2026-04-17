import os
import time
from typing import Any

import redis


def get_redis_url() -> str:
    return os.getenv("REDIS_URL", "redis://redis:6379/0")


def create_redis_client() -> redis.Redis:
    return redis.Redis.from_url(get_redis_url(), decode_responses=True)


def wait_for_redis(client: redis.Redis, timeout_s: int = 30) -> None:
    deadline = time.time() + timeout_s
    last_error: Any = None
    while time.time() < deadline:
        try:
            client.ping()
            return
        except Exception as e:  # noqa: BLE001
            last_error = e
            time.sleep(1)
    raise RuntimeError(f"Redis not ready after {timeout_s}s: {last_error}")


def get_counter(client: redis.Redis) -> int:
    value = client.get("counter")
    return int(value) if value is not None else 0


def incr_counter(client: redis.Redis) -> int:
    return int(client.incr("counter"))

