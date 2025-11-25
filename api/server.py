from __future__ import annotations

import uuid
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from core.engine import Engine, Job
from router.policy import Router, GenerationRequest
from api.schemas import GenerateRequest, JobResponse

engine = Engine()
router = Router()
app = FastAPI(title="2GP2 Video AI API")


@app.post("/v1/generate", response_model=JobResponse)
def generate(req: GenerateRequest):
    job_id = str(uuid.uuid4())
    gen_req = GenerationRequest(
        prompt=req.prompt,
        num_frames=req.num_frames,
        fps=req.fps,
    )
    graph = router.build_generation_graph(gen_req)
    job = Job(id=job_id, graph=graph, meta={"prompt": req.prompt})
    engine.submit(job)
    return JobResponse(id=job_id, status=job.status)


@app.get("/v1/jobs/{job_id}", response_model=JobResponse)
def get_job(job_id: str):
    job = engine.get(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="job not found")

    num_frames = len(job.result.frames) if job.result else None
    fps = job.result.fps if job.result else None

    return JobResponse(
        id=job.id,
        status=job.status,
        error=job.error,
        num_frames=num_frames,
        fps=fps,
    )
