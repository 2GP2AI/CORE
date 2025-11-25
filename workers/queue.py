from __future__ import annotations

import queue
from typing import Generic, TypeVar

T = TypeVar("T")


class SimpleQueue(Generic[T]):
    def __init__(self) -> None:
        self._q: "queue.Queue[T]" = queue.Queue()

    def put(self, item: T) -> None:
        self._q.put(item)

    def get(self, timeout: float | None = None) -> T:
        return self._q.get(timeout=timeout)

    def task_done(self) -> None:
        self._q.task_done()
