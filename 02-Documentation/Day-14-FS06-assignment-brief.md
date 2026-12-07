# Day 14 – FS06 LLM API Integration – Assignment Brief

Source: `References/curriculum-fullstack-days-09-20.md` rows A127–A135 (official text wins) and the learner's Day 14 request (2026-12-02).
Status: In Progress. Nothing is submitted.

## Learning objectives (A127)
- Call LLM APIs safely from application code.
- Use structured outputs and streaming.
- Ship an AI feature with fallbacks.
- Day pass: lab rubric average >= 3.5 with no criterion below 3; quiz >= 80%.

## Activities
| Row | Activity | Check (official) |
|---|---|---|
| A128 | First Messages API call from Python with a system prompt; print text and token usage | system + user messages, timeout and error handling; handles 429/timeout gracefully; key from env |
| A129 | Same prompt via the OpenAI Responses API; compare request/response shapes | same as A128 |
| A130 | Extract name/company/intent from 5 sample emails into a Pydantic model with structured outputs | schema-validated object; invalid output triggers retry or error |
| A131 | Stream output to the terminal, sync and async | streaming visible |
| A132 | Vercel AI SDK (`streamText`, `useChat`) streaming chat | 'AI suggest category & priority' on the ticket form; user can accept/override; suggestion logged |
| A133 | FastAPI `/chat` endpoint that streams, called from React | same as A132 |
| A134 | **Lab: AI triage** (category, priority, suggested reply) with human override | rubric 1–5: structured-output reliability >= 95% valid; category accuracy >= 80% on 20 cases; fallback and error handling; PII masking; UX for override. Pass: average >= 3.5 |
| A135 | Knowledge check, 4 questions | >= 80% (learner, LMS) |

Lab instructions (A134): 1) prompt + schema in version control; 2) backend endpoint with timeout, retry, fallback ('manual triage');
3) UI shows suggestion, agent accepts/edits; 4) evaluate on 20 synthetic tickets: category accuracy, log tokens and latency;
5) no PII sent beyond policy (mask emails/phones). Expected evidence: code, prompt file, evaluation table, latency/token log.
Required tools: OpenAI/Anthropic/Azure OpenAI SDK (approved provider), Pydantic, FastAPI, React.

## Learner decisions (2026-12-02)
- **Provider: Groq.** The learner provides only `GROQ_API_KEY` (free tier) and asked that Groq and the Groq SDK be the actual provider for every live call:
  API examples, structured outputs, sync/async streaming, triage and the 20-ticket evaluation. Anthropic and OpenAI stay in the documentation
  as comparisons; no Anthropic or OpenAI key is required.
  - Deviation to disclose: A134 lists OpenAI/Anthropic/Azure OpenAI as approved providers. The reviewer has to accept Groq.
  - The Responses API example (A129) uses the official OpenAI Python SDK pointed at Groq's OpenAI-compatible endpoint, because the Groq SDK
    has no Responses resource. It is still a Groq call with the Groq key.
- Primary web path: FastAPI + React (A133). The Vercel AI SDK (A132) is documented as concepts only; it is not implemented because the app is
  Vite + React with a FastAPI backend (no Next.js route handlers).



## Deliverables
Code (backend, frontend, activities), prompt files, Pydantic schemas, 20-ticket dataset with labels fixed before the first run, evaluation
table and token/latency log, tests (unit, API, frontend, Playwright), evidence with index, README, `.env.example`, Google Doc, private repo
`Full-Stack-Day-14` with a feature branch and PR (not merged without the learner), separate knowledge-check notes (local only).

## Missing inputs / learner actions
- `GROQ_API_KEY` in `Day-14-FS06/01-Code/.env` (git-ignored).
  
