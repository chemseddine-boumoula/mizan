<!-- Owner: BE -->

# MIZAN Team Ownership & Hackathon Plan

## Team Overview

| Role | Owner | Handle | Git Branch |
| --- | --- | --- | --- |
| Backend | BE | `@be-user` | `feat/backend` |
| AI / ML & Optimization | AI | `@ai-user` | `feat/ai-engine` |
| Frontend | FE | `@fe-user` | `feat/frontend` |
| Data + Presentation | DP | `@dp-user` | `feat/data-pitch` |

---

## BE — Backend (`@be-user`)

- **Git branch**: `feat/backend`
- **Owned files**:
  - `.gitignore`, `.env.example`, `docker-compose.yml`, `TEAM.md`, `.github/CODEOWNERS`
  - `README.md` (Shared with DP)
  - `backend/requirements.txt`
  - `backend/app/__init__.py`, `backend/app/main.py`, `backend/app/config.py`
  - `backend/app/api/*` (`health`, `reservoirs`, `network`, `demand`, `scenarios`, `allocations`, `forecasts`, `sensors`, `alerts`)
  - `backend/app/schemas/*`, `backend/app/repositories/*`, `backend/app/db/*`
  - `backend/tests/__init__.py` (Shared with AI), `backend/tests/test_api_stubs.py`
  - `scripts/load_data.py`, `scripts/simulate_leak.py`
  - `docs/api-contract.md`, `docs/openapi.json`
  - `iot/README.md`
- **First 3 tasks**:
  1. Stand up PostgreSQL + FastAPI skeleton via `docker-compose.yml` and wire `/health`.
  2. Define SQLAlchemy models (`reservoirs`, `network`, `sensors`, `alerts`) and Pydantic schemas.
  3. Finalize `docs/api-contract.md` and `docs/openapi.json` and implement repository/API endpoints calling `AI` service stubs.
- **Needs from others**:
  - From **AI**: Input/output schemas and function signatures for `demand`, `simulation`, `risk`, `forecast`, and `optimizer`.
  - From **FE**: Exact payload fields and filter query params required by dashboard, simulator, and allocation views.
  - From **DP**: Clean seed CSV/JSON datasets in `data/seed/` matching DB tables for `scripts/load_data.py`.

---

## AI — AI/ML & Optimization (`@ai-user`)

- **Git branch**: `feat/ai-engine`
- **Owned files**:
  - `backend/app/services/__init__.py`
  - `backend/app/services/demand.py`
  - `backend/app/services/simulation.py`
  - `backend/app/services/risk.py`
  - `backend/app/services/forecast.py`
  - `backend/app/services/optimizer.py`
  - `backend/tests/__init__.py` (Shared with BE), `backend/tests/test_services_stubs.py`
- **First 3 tasks**:
  1. Implement PuLP water-allocation linear optimizer in `optimizer.py` with sector priority constraints.
  2. Implement leak/drought hydraulic scenario simulation and risk scoring in `simulation.py` and `risk.py`.
  3. Implement baseline demand estimation and inflow/demand forecasting in `demand.py` and `forecast.py`.
- **Needs from others**:
  - From **BE**: Database repository interfaces and Pydantic request/response models.
  - From **DP**: Historical reservoir levels, demand profiles, and network topology seed data in `data/processed/`.
  - From **FE**: Scenario slider parameters (leak severity, drought factor, allocation weights) to support in simulation/optimizer.

---

## FE — Frontend (`@fe-user`)

- **Git branch**: `feat/frontend`
- **Owned files**:
  - `frontend/package.json`
  - `frontend/app/[lang]/layout.tsx`, `frontend/app/[lang]/page.tsx`
  - `frontend/app/[lang]/dashboard/page.tsx`, `frontend/app/[lang]/simulator/page.tsx`, `frontend/app/[lang]/allocation/page.tsx`
  - `frontend/components/`, `frontend/components/leak/`
  - `frontend/lib/`, `frontend/mocks/`
  - `frontend/messages/ar.json`, `frontend/messages/fr.json`, `frontend/messages/en.json`
- **First 3 tasks**:
  1. Bootstrap Next.js App Router with `[lang]` i18n (`ar` RTL, `fr`, `en`) and base layout/navigation.
  2. Build interactive MapLibre network/reservoir map and KPI cards on `dashboard` using `frontend/mocks/` first.
  3. Build leak `simulator` (`components/leak/`) and `allocation` comparison views wired to backend API endpoints.
- **Needs from others**:
  - From **BE**: Final `docs/api-contract.md` endpoints, CORS config, and JSON response shapes.
  - From **AI**: Risk thresholds, alert severity levels, and KPI definitions to display accurately.
  - From **DP**: GeoJSON coordinates for reservoirs/pipes, regional labels in `ar`/`fr`/`en`, and narrative metrics for demo views.

---

## DP — Data + Presentation (`@dp-user`)

- **Git branch**: `feat/data-pitch`
- **Owned files**:
  - `data/seed/`, `data/processed/`, `data/raw/`
  - `docs/demo-script.md`, `docs/slides/`
  - `README.md` (Shared with BE)
- **First 3 tasks**:
  1. Gather and normalize water reservoir, network, and demand seed datasets into `data/seed/` and `data/processed/`.
  2. Draft the end-to-end 3-minute hackathon pitch storyline and live click-path in `docs/demo-script.md`.
  3. Build pitch deck slides in `docs/slides/` aligned with live dashboard and leak-simulation demo scenarios.
- **Needs from others**:
  - From **BE**: Seed schema requirements (`load_data.py`) and reliable demo endpoints / leak trigger script (`simulate_leak.py`).
  - From **AI**: Quantified impact numbers (water saved, deficit reduction) from sample optimizer runs for slides.
  - From **FE**: High-resolution screenshots/recordings and exact UI flow order to synchronize `docs/demo-script.md`.
