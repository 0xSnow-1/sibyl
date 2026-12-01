# Tech stack

## Choices

- Language and runtime: Python 3.13 with uv.
  Found in `.python-version`, `pyproject.toml`, and `uv.lock`.
  The pipeline is sync Python, so a sync Celery worker fits.
- Backend framework: FastAPI, Pydantic AI, and pydantic-settings.
  Found in `pyproject.toml` and `app/`.
  Models are OpenAI-compatible, so a provider is a config change.
- Dashboard: React 19, Vite 8, TypeScript 6, Tailwind 4, shadcn, and Radix UI.
  Found in `dashboard/package.json`.
- Database: Postgres, with Supabase migrations and psycopg.
  Found in `supabase/migrations/` and `app/db.py`.
  The demo uses the Supabase free tier.
- Queue: Celery with Redis as broker and result backend.
  Decided for operational maturity.
  The demo uses the Upstash free tier.
  The existing Postgres claim-then-process unique constraint stays as the idempotency guard.
- Models: Cerebras `qwen-3.8-27b` for classification and NVIDIA `nemotron-3-ultra-550b-a55b` for the reply.
  Found as defaults in `app/config.py`.
  The `provider:model` mapping lives in `app/ai/models.py`.
- Deployment: Oracle Cloud Always Free ARM VM runs Docker Compose.
  A Cloudflare Tunnel publishes it.
  Decided over AWS because the user is not comfortable with AWS terms.
- Testing: pytest for core logic.
  Decided.

## Constraints

- The deterministic boundary must not be bypassed.
  The model cannot promise a refund, shipment, replacement, date, or call.
  Risky cases escalate.
- Changes to prompts or model configuration require an eval run.
- No secrets in the repo or the image.
  `.env` and `credentials.json` stay local or on the host.
- The public demo must not send real email.
  It shows the decision and the reply only.
- The demo calls live models.
  It needs a per-session rate limit and a result cache.
- CI is advisory today.
  This constitution makes tests part of the commit gate.

## Testing

- Framework: pytest.
  Tests live in `tests/`.
- Cover `app/ai/rules.py`, `app/guards.py`, `app/email_format.py`, and `app/pipeline.py`.
  Use fakes for Gmail and the models.
- Before a commit, these must pass: pytest, dashboard typecheck, dashboard lint, and dashboard build.
- The eval suite stays manual because it calls paid models.
  Record each run in `evals/RESULTS.md`.

## How to run

Local, from `sibyl/`:

```bash
uv sync
uv run python -m scripts.seed_knowledge_base
uv run uvicorn app.main:app --reload --port 8000
uv run python -m app.poller
```

Dashboard:

```bash
cd dashboard
npm install
npm run dev
```

Tests, target:

```bash
uv run pytest
```

Docker:

```bash
docker compose up -d --build
```

## Project structure

```text
app/ai/          classifier, reply agent, decide, rules, schemas, model mapping
app/             config, db, email_format, gmail, guards, main, pipeline, poller
dashboard/       React admin UI
evals/           golden set, assertions, run artifacts
knowledge_base/  brand, products, shipping, returns, escalation docs
scripts/         Gmail OAuth, inbox check, and KB seeding
supabase/        Postgres schema migrations
Dockerfile       dashboard build plus Python runtime
docker-compose.yml
```
