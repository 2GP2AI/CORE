from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any
from core.graph import Graph
from core.buffers import FrameBuffer
from models.video_backend import get_video_backend
from models.safety import SafetyChecker


@dataclass
class GenerationRequest:
    prompt: str
    num_frames: int = 96
    fps: int = 24
    seed: int | None = None
    mode: str = "standard"  # could be: ultra, fast, meme, etc.


class Router:
    """Builds graphs for different product surfaces / presets."""

    def __init__(self) -> None:
        self.backend = get_video_backend()
        self.safety = SafetyChecker()

    def build_generation_graph(self, req: GenerationRequest) -> Graph:
        backend = self.backend
        safety = self.safety

        g = Graph()

        def layout_pass(buf: FrameBuffer) -> FrameBuffer:
            return backend.make_layout(buf, req.prompt)

        def motion_pass(buf: FrameBuffer) -> FrameBuffer:
            return backend.add_motion(buf, req.num_frames, fps=req.fps)

        def render_pass(buf: FrameBuffer) -> FrameBuffer:
            return backend.render_frames(buf)

        def safety_pass(buf: FrameBuffer) -> FrameBuffer:
            safety.enforce(buf, prompt=req.prompt)
            return buf

        g.add("layout", layout_pass)
        g.add("motion", motion_pass)
        g.add("render", render_pass)
        g.add("safety", safety_pass)
        return g
