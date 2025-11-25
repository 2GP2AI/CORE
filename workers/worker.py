from __future__ import annotations

import threading
from typing import Callable
from workers.queue import SimpleQueue
from telemetry.logger import get_logger

log = get_logger(__name__)


class Worker(threading.Thread):
    """Very small background worker.

    In a real stack you'd run many of these across machines. Here we mostly use
    it to demonstrate how the Engine could be consumed by an async queue.
    """

    def __init__(self, fn: Callable[[], None], *, name: str = "worker") -> None:
        super().__init__(daemon=True, name=name)
        self._fn = fn

    def run(self) -> None:
        log.info("Worker %s started", self.name)
        self._fn()
