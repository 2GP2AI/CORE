from __future__ import annotations

from core.buffers import FrameBuffer


class VideoBackend:
    """Mock backend abstraction.

    In a real implementation this would wrap a diffusion / transformer video
    model. Here we only manipulate FrameBuffer metadata and generate dummy
    frames so the plumbing is realistic but lightweight.
    """

    def make_layout(self, buf: FrameBuffer, prompt: str) -> FrameBuffer:
        # noop for demo
        return buf

    def add_motion(self, buf: FrameBuffer, num_frames: int, fps: int) -> FrameBuffer:
        buf.fps = fps
        buf.add_dummy_frames(num_frames)
        return buf

    def render_frames(self, buf: FrameBuffer) -> FrameBuffer:
        # In a real system we'd convert latent frames to RGB here.
        return buf


_backend: VideoBackend | None = None


def get_video_backend() -> VideoBackend:
    global _backend
    if _backend is None:
        _backend = VideoBackend()
    return _backend
