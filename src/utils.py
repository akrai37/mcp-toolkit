"""Small utility helpers."""
from __future__ import annotations

import functools
import re
import time
from typing import Callable, TypeVar

T = TypeVar("T")


def slugify(text: str) -> str:
    """Turn an arbitrary string into a URL-safe slug."""
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def retry(attempts: int = 3, delay: float = 0.2) -> Callable[[Callable[..., T]], Callable[..., T]]:
    """Retry decorator for flaky functions."""
    def decorator(fn: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(fn)
        def wrapper(*args, **kwargs) -> T:
            last_exc: Exception | None = None
            for _ in range(attempts):
                try:
                    return fn(*args, **kwargs)
                except Exception as exc:
                    last_exc = exc
                    time.sleep(delay)
            assert last_exc is not None
            raise last_exc
        return wrapper
    return decorator
