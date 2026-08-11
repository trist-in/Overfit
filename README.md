# ML Interview Prep Platform

An interview-prep platform for the gap left open by NeetCode (general DSA) and
TensorPrep (NumPy/Pandas/PyTorch drills): **algorithms implemented from
scratch, ML system design, MLOps, and eventually AI-driven mock interviews.**

Six curriculum tracks, free + paid tiers. See `ml-interview-150.md` and the
roadmap docs for the full content list and phased build plan this structure
is designed around.

## Status

This is a skeleton — routers, models, and services are stubbed with
`NotImplementedError` / `raise NotImplementedError` placeholders. It exists to
fix the shape of the project before filling it in phase by phase.

## Project structure

```
.
├── backend/                  FastAPI application
│   ├── app/
│   │   ├── main.py           App entrypoint, router registration
│   │   ├── config.py         Settings loaded from environment variables
│   │   ├── database.py       SQLAlchemy engine/session setup
│   │   ├── routers/          HTTP route handlers (thin — delegate to services)
│   │   ├── models/           SQLAlchemy ORM models
│   │   ├── schemas/          Pydantic request/response schemas
│   │   ├── services/         Business logic (kept separate from routers)
│   │   └── core/             Cross-cutting concerns: auth, rate limiting
│   ├── alembic/               Database migrations
│   ├── tests/
│   └── Dockerfile
│
├── frontend/                 Next.js application
│   ├── app/
│   │   ├── page.tsx           Landing page
│   │   ├── practice/[track]/  Problem list per track
│   │   └── problem/[id]/      Individual problem + solution page
│   ├── components/
│   ├── lib/api.ts             Backend API client
│   └── Dockerfile
│
├── content/                  Markdown source for problems/solutions,
│                              organized by track. Authored in Phase 1,
│                              before the interactive app exists, then
│                              imported into the database.
│
├── .github/workflows/ci.yml  Lint + test on PR, build on merge to main
├── docker-compose.yml        Local dev: db + backend + frontend
├── requirements.txt          Backend Python dependencies
└── .env.example              Required environment variables (copy to .env)
```

## The six tracks

1. **NumPy / Pandas / Python fluency** — coding warm-ups
2. **Algorithms from scratch** — linear/logistic regression, k-means, decision
   trees, backprop, PCA, optimizers, implemented by hand
3. **ML theory** — bias-variance, evaluation metrics, optimization, deep
   learning fundamentals, classical ML tradeoffs
4. **ML system design** — ranking, recommendation, fraud detection, LLM
   product design, structured around a clarify → data → model → serve →
   monitor framework
5. **MLOps / production ML** — drift detection, CI/CD for models, feature
   stores, deployment strategies, monitoring
6. **Applied / behavioral-with-technical-depth** — project walkthroughs,
   case-style debugging scenarios, structured behavioral stories

Tracks 4 and 5 are the actual differentiation — see the roadmap docs for why.

## Local development

Prerequisites: Docker, Docker Compose.

```bash
cp .env.example .env          # fill in real values as features need them
docker compose up --build
```

- Backend: http://localhost:8000 (docs at `/docs`)
- Frontend: http://localhost:3000
- Postgres: localhost:5432

Running the backend outside Docker:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --app-dir backend
```

Running migrations:

```bash
cd backend
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## Build order (matches the phased roadmap)

- **Phase 0-1**: content only — write files under `content/`, no app required
- **Phase 2**: wire up `routers/problems.py`, `routers/progress.py`, seed the
  database from `content/`, ship the free-tier app
- **Phase 3**: `routers/users.py` subscription fields, Stripe webhook handling
- **Phase 4**: `routers/sessions.py` and `services/interviewer_service.py` —
  the AI mock interviewer, gated by tier and rate-limited from day one

## Environment variables

See `.env.example`. Nothing beyond `DATABASE_URL` is required until the
corresponding phase begins — `ANTHROPIC_API_KEY` isn't needed until Phase 4,
`STRIPE_SECRET_KEY` isn't needed until Phase 3.

## Testing

```bash
pytest backend/tests
```

CI runs lint + tests on every PR and blocks merge on failure — see
`.github/workflows/ci.yml`.
