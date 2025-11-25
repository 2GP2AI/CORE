from __future__ import annotations

import time
from contextlib import contextmanager
from typing import Dict


class Metrics:
    """Super small in‑process metrics façade.

    You can replace this with Prometheus / OpenTelemetry later without touching
    the rest of the code.
    """

    def __init__(self) -> None:
        self.counters: Dict[str, int] = {}

    def inc(self, name: str, value: int = 1) -> None:
        self.counters[name] = self.counters.get(name, 0) + value

    @contextmanager
    def time_block(self, name: str):
        start = time.time()
        try:
            yield
        finally:
            elapsed = time.time() - start
            self.inc(f"{name}_ms", int(elapsed * 1000))


metrics = Metrics()
