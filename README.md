<!-- Owner: DP + BE -->

# MIZAN

Water-resource decision-support platform built in a 48-hour hackathon.

## Stack

- **Backend**: FastAPI, PostgreSQL, SQLAlchemy
- **AI / Optimization**: PuLP (linear programming), forecasting & risk services
- **Frontend**: Next.js, MapLibre GL
- **Data & Presentation**: Seed datasets, demo script, pitch slides

## Repository Layout

- `backend/` — FastAPI application, database layer, AI/optimization services, tests
- `frontend/` — Multilingual Next.js (`ar`, `fr`, `en`) dashboard, simulator, and allocation UI
- `scripts/` — Data loading and leak simulation CLI scripts
- `data/` — Seed, processed, and raw datasets
- `docs/` — API contract, OpenAPI spec, demo script, and slides
- `iot/` — Optional IoT sensor integration notes
- `TEAM.md` — Team ownership, first tasks, dependencies, and Git branches
