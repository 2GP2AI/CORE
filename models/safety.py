from __future__ import annotations

from core.buffers import FrameBuffer


class SafetyChecker:
    """Toy safety checker.

    In production this would run a stack of models / heuristics. Here we only
    expose a hook so the rest of the code looks realistic.
    """

    def enforce(self, buf: FrameBuffer, prompt: str) -> None:
        # This is intentionally a no‑op, but you could raise exceptions here
        # based on blocked keywords in `prompt`.
        return
