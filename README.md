# 2GP2 · Next‑Gen Video AI Engine

2GP2 is an experimental video AI engine designed for:
- ultra‑fast prompt‑to‑video generation,
- neural‑level motion editing,
- and meme / creator workflows.

This repository is structured as if it were a real production codebase: it includes
a core engine, routing layer, workers, telemetry and example pipelines. The code
is written to be readable and hackable – you can treat it as a reference architecture
for your own AI video backend.

> **Note:** this repo is a conceptual / demo implementation. It does not ship any
> proprietary weights or closed models – only glue‑logic, interfaces and mock
> components that you can extend with your own models.

## High‑Level Architecture

- `core/` – runtime graph, jobs, frame buffers and device management.
- `router/` – high‑level orchestration and policy layer.
- `models/` – adapters around diffusion / video models (mocked here).
- `api/` – HTTP API surface (FastAPI) for prompt‑to‑video and editing calls.
- `workers/` – async background workers for long‑running generations.
- `telemetry/` – minimal metrics + logging helpers.
- `examples/` – small end‑to‑end examples and notebooks.

The idea: you send a prompt, the router builds a graph of passes (layout → motion
field → render → post), each pass becomes a job in the core engine, and workers
execute those jobs on available devices.

## Quick Start

```bash
# 1. Create a virtualenv
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the HTTP API
uvicorn api.server:app --reload --port 8023
```

Then you can call:

```bash
curl -X POST http://localhost:8023/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "cinematic winter café, two women laughing, snow, shallow depth of field",
    "num_frames": 96,
    "fps": 24
  }'
```

The response contains a job id; you can poll `/v1/jobs/{id}` to check status and
download the final MP4 from `/v1/jobs/{id}/result`.

## Repo Layout

```text
core/
  engine.py        # main scheduling loop and job execution
  graph.py         # computational graph / passes
  buffers.py       # frame buffers, lazy tensors, memory pools

router/
  policy.py        # routing policies, safety hooks, latency tiers
  preset_builder.py# helpers to build pipelines from presets

models/
  video_backend.py # abstraction over the underlying video model
  safety.py        # mock safety checker + filters

api/
  server.py        # FastAPI app
  schemas.py       # Pydantic request / response models

workers/
  queue.py         # in‑memory queue abstraction
  worker.py        # async worker that consumes jobs

telemetry/
  logger.py        # structured logging
  metrics.py       # very small metrics façade

examples/
  simple_generate.py
  edit_motion.py
```

## License

For demo / educational use only. No warranty. Use at your own risk.
