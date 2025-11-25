from __future__ import annotations

import queue
import threading
import time
from dataclasses import dataclass, field
from typing import Callable, Dict, Optional, Any, List
from .graph import Graph
from .buffers import FrameBuffer
from telemetry.logger import get_logger

log = get_logger(__name__)


@dataclass
class Job:
    id: str
    graph: Graph
    created_at: float = field(default_factory=time.time)
    status: str = "queued"
    result: Optional[FrameBuffer] = None
    error: Optional[str] = None
    meta: Dict[str, Any] = field(default_factory=dict)


class Engine:
    """Very small job engine that executes Graph objects in a worker thread.

    In a real system this would be much more complex (multi‑GPU, multi‑host,
    priorities, preemption, etc). Here we keep it deliberately compact but with
    realistic structure so it's easy to extend.
    """

    def __init__(self) -> None:
        self._jobs: Dict[str, Job] = {}
        self._queue: "queue.Queue[Job]" = queue.Queue()
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._running = False

    def start(self) -> None:
        if self._running:
            return
        self._running = True
        self._thread.start()
        log.info("Engine loop started")

    def submit(self, job: Job) -> Job:
        if not self._running:
            self.start()
        self._jobs[job.id] = job
        self._queue.put(job)
        log.info("Job submitted", extra={"job_id": job.id})
        return job

    def get(self, job_id: str) -> Optional[Job]:
        return self._jobs.get(job_id)

    # --- internal ---------------------------------------------------------

    def _loop(self) -> None:
        while self._running:
            try:
                job = self._queue.get(timeout=0.1)
            except queue.Empty:
                continue

            log.info("Job started", extra={"job_id": job.id})
            job.status = "running"
            try:
                result = job.graph.run()
                job.result = result
                job.status = "finished"
                log.info("Job finished", extra={"job_id": job.id})
            except Exception as exc:  # noqa: BLE001
                job.status = "failed"
                job.error = str(exc)
                log.exception("Job failed", extra={"job_id": job.id})

            self._queue.task_done()
