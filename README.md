# Full-Stack-Day-14 – FS06 LLM API Integration: AI triage with human override

Adds AI ticket triage (category, priority, suggested reply) with a human decision, PII masking, retries and a
manual-triage fallback, plus a streaming help-desk assistant, to the ticket application from
Full-Stack-Day-13 (commit `73b7155`, copied unchanged; manifest `02-Documentation/reused-code-day13-73b7155.sha256`).

**Provider: Groq** (learner's decision: the only key available). The curriculum lists OpenAI/Anthropic/Azure OpenAI as
approved providers, so the reviewer has to accept this substitution. Anthropic and OpenAI are covered as comparisons in
the documentation; the OpenAI Responses API example runs through the OpenAI SDK against Groq's OpenAI-compatible endpoint.

| Part | Where |
|---|---|
| Activities 1–2: API calls, Responses API, structured outputs, sync/async streaming | `01-Code/llm-activities/` |
| AI package: provider, masking, triage, chat, logging | `01-Code/backend/src/ticket_api/ai/` |
| Prompts (versioned) | `01-Code/backend/src/ticket_api/ai/prompts/` |
| Pydantic schemas | `ai/triage.py` (`TriageSuggestion`), `schemas.py` (`Triage`, `TriageDecisionCreate`, `ChatRequest`) |
| API contract | `01-Code/backend/docs/openapi-spec.json` |
| Evaluation dataset, runner and results | `01-Code/backend/eval/` |
| Triage panel and assistant page | `01-Code/frontend/src/components/TriagePanel.tsx`, `pages/AssistantPage.tsx` |
| Spec | `01-Code/specs/002-ai-triage/spec.md` |
| Brief, AI usage log, documents | `02-Documentation/` |
| Evidence | `03-Evidence/` (index: `evidence-index.md`) |

## Setup
Requirements: Python 3.12+ with `uv`, Node 22+.

    cp 01-Code/backend/.env.example 01-Code/.env   # then fill GROQ_API_KEY and JWT_SECRET; never commit .env

Without `GROQ_API_KEY` everything still runs: triage answers "unavailable" and agents triage manually; the chat returns 503.

Run (two terminals, in `01-Code`):

    cd backend && uv sync && uv run alembic upgrade head
    SEED_PASSWORD='choose-12-or-more' PYTHONPATH=src uv run python -m ticket_api.seed
    CORS_ORIGINS=http://localhost:5173 uv run --env-file ../.env uvicorn ticket_api.main:app --app-dir src --port 8010

    cd frontend && cp .env.example .env && npm ci && npm run dev

Sign in as `chen@example.com` (agent) to see the Triage panel on a ticket; the Assistant page is in the top navigation.

## Activities, evaluation and tests

    cd 01-Code/llm-activities && uv sync && uv run --env-file ../.env python -m activities.a1_groq_chat   # see its README
    cd 01-Code/backend && uv run --env-file ../.env python eval/run_eval.py --run run-1                 # 20 tickets

    cd 01-Code/backend && uv run pytest && uv run ruff check .
    cd 01-Code/llm-activities && uv run pytest && uv run ruff check .
    cd 01-Code/frontend && npm run lint && npm run typecheck && npm test && npm run build
    cd 01-Code/frontend && npm run e2e          # stub provider; E2E_REAL_AI=1 uses real Groq from 01-Code/.env

The end-to-end run starts its own APIs: 8020 (Day 13 SLA tests), 8022 (AI through a local stub provider on 8030),
8021 (provider unreachable, for the fallback). Unit and API tests never call a real provider.

## Results and document
Evaluation (real Groq, 20 synthetic tickets): category accuracy 18/20 = 90%, structured-output reliability 20/20 = 100%,
16,729 tokens, mean latency 757 ms (`01-Code/backend/eval/results/run-1/`). Pull request #1 merged.
Document: https://docs.google.com/document/d/1KeXs870ExKbCneGR6Q26u3NDLVP5oPqWI_ICMZPyS8U/edit (private).
