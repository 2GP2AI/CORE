"""Minimal example that calls the in‑process API without HTTP."""

from core.engine import Engine, Job
from router.policy import Router, GenerationRequest

if __name__ == "__main__":
    engine = Engine()
    router = Router()

    req = GenerationRequest(
        prompt="cinematic winter café, two women laughing, snow outside",
        num_frames=48,
        fps=24,
    )
    graph = router.build_generation_graph(req)
    job = Job(id="demo-job", graph=graph)

    engine.submit(job)

    # Busy‑wait for demo purposes only.
    import time

    while job.status not in {"finished", "failed"}:
        time.sleep(0.1)

    print("Job status:", job.status)
    if job.result:
        print("Frames:", len(job.result.frames), "FPS:", job.result.fps)
