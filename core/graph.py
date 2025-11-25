from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, List, Any
from .buffers import FrameBuffer
from telemetry.logger import get_logger

log = get_logger(__name__)


@dataclass
class Node:
    name: str
    fn: Callable[[FrameBuffer], FrameBuffer]


@dataclass
class Graph:
    """Tiny linear graph for video passes.

    Each node takes a FrameBuffer and returns a FrameBuffer. In reality this
    would be a DAG with branches, conditionals, etc, but linear is enough to
    demo the idea.
    """

    nodes: List[Node] = field(default_factory=list)

    def add(self, name: str, fn: Callable[[FrameBuffer], FrameBuffer]) -> "Graph":
        self.nodes.append(Node(name=name, fn=fn))
        return self

    def run(self) -> FrameBuffer:
        buf = FrameBuffer.empty()
        for node in self.nodes:
            log.info("Running pass %s", node.name)
            buf = node.fn(buf)
        return buf
