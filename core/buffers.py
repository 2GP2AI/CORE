from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, List
import numpy as np


@dataclass
class FrameBuffer:
    """Very small stand‑in for a tensor batch of video frames.

    We intentionally keep this extremely minimal so it stays framework‑agnostic.
    You can swap the internals for torch / jax / whatever you prefer.
    """

    frames: List[np.ndarray] = field(default_factory=list)
    fps: int = 24

    @classmethod
    def empty(cls, fps: int = 24) -> "FrameBuffer":
        return cls(frames=[], fps=fps)

    def add_dummy_frames(self, num_frames: int, height: int = 256, width: int = 256) -> None:
        """Populate the buffer with synthetic frames.

        This is just to prove the pipeline works end‑to‑end without shipping any
        model weights.
        """
        for _ in range(num_frames):
            frame = np.zeros((height, width, 3), dtype=np.uint8)
            self.frames.append(frame)
