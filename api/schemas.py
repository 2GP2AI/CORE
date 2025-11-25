from __future__ import annotations

from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    prompt: str = Field(..., description="Text prompt that describes the scene.")
    num_frames: int = Field(96, ge=8, le=600)
    fps: int = Field(24, ge=8, le=60)


class JobResponse(BaseModel):
    id: str
    status: str
    error: str | None = None
    num_frames: int | None = None
    fps: int | None = None
