# Day 14 – Evidence index

Live = the command ran when the picture was taken. Saved = a stored result displayed again, no new run.
Terminal pictures come from a separate Terminal window captured on its own (`screencapture -l`); every `.png` has a `.txt` with the same output.
The Groq key was read from an untracked env file outside the repository and appears in no file, log or picture (checked with a `gsk_` search over the workspace and the git history).

| File | Shows | Live / saved |
|---|---|---|
| `00-baseline-tests.txt` | Day 13 baseline before any change: 174 backend, 53 frontend tests | live |
| `10-act1-groq-chat-live.png/.txt` | Activity 1A: Groq chat completion with system + user message, answer, tokens 113 + 183, 768 ms | live, real Groq |
| `11-act1-timeout-live.png/.txt` | Real request with a 0.05 s timeout: handled message, exit code 3. Recaptured once unbuffered: the first capture showed the error line before the header | live, real Groq |
| `12-act1-429-simulated.png/.txt` | 429 handling: two waits with Retry-After, then a clear message. Requests go to a local mock that answers 429 (labelled SIMULATED) | live, simulated 429 |
| `13-act1-openai-responses-live.png/.txt` | Activity 1B: OpenAI Responses API (`instructions`, `input`, `output_text`, `usage`) served by Groq; tokens 113 + 161 | live, real Groq |
| `14-act2-structured-live.png/.txt` | Activity 2A: 5 emails, strict JSON Schema, Pydantic validation, 5/5 valid; outputs in `llm-activities/output/structured-20261202T084337Z.json`. An earlier identical run (`...084315Z.json`) was recaptured because the long schema pushed the command off screen | live, real Groq |
| `15-act2-invalid-retry.png/.txt` | Invalid-output path: E2's first answer replaced by broken JSON (SIMULATED), validation error, real second call valid; `...084343Z.json` | live, injected invalid output |
| `16-act2-stream-sync-live.png/.txt` | Sync streaming: 257 pieces, first at 603 ms, last at 822 ms; timeline `output/stream-sync-20261202T084453Z.json` | live, real Groq |
| `16b-act2-stream-sync-first-run-reasoning-used-all-tokens.png/.txt` | First sync run: all 600 completion tokens used for hidden reasoning, no text (kept as a finding) | live, real Groq |
| `17-act2-stream-async-live.png/.txt` | Async streaming: two streams interleaved ([A]/[B]), heartbeat 8 ticks in 729 ms; `output/stream-async-20261202T084458Z.json` | live, real Groq |
| `17b-act2-stream-async-first-run.png/.txt` | First async run, before arrival times were recorded | live, real Groq |
| `20-eval-run-1-live.txt` | Evaluation run of the 20 tickets, one line per ticket | live, real Groq |
| `20-eval-run-1-ai-log.jsonl` | The application's AI log lines for those 20 requests (timestamp prefix + JSON: request id, model, prompt version, tokens, latency, attempts, masked counts) | live, real Groq |
| `21-eval-results-table-saved.png/.txt` | `eval/results/run-1/results.md`: evaluation table and measures | saved |
| `22-eval-ai-log-saved.png/.txt` | First four AI log lines | saved |
| `30-e2e-ai-suggestion.png` | Playwright: agent sees the AI suggestion; form still has the ticket's own values; 1 email and 1 phone masked | live, real Groq |
| `31-e2e-decision-applied.png` | After Accept + edited priority: ticket shows the agent's values, reply posted as comment, "You edited the AI suggestion" | live, real Groq |
| `32-e2e-provider-down-manual.png` | Provider unreachable: clear message, manual triage form filled | live (API pointed at a closed port) |
| `33-e2e-chat-streaming-stub-provider.png` | Assistant mid-answer ("Try restarting", Answering…, Stop) | live, local stub provider |
| `34-e2e-chat-complete.png` | Assistant answer from real Groq with prompt `chat-v2` (plain text) | live, real Groq |
| `34b-e2e-chat-chat-v1-raw-markdown.png` | Same question with `chat-v1`: raw Markdown `**` shown; led to `chat-v2` | live, real Groq |
| `40-e2e-real-groq-live.txt` | Playwright run with real Groq, 8/8 passed (5 AI + 3 Day 13 SLA) | live, real Groq |
| `41`–`44-e2e-regression-sla-*.png` | Day 13 SLA screens from the first real-provider Playwright run (renamed from the Day 13 names the spec writes) | live |
| `45-e2e-stub-provider-live.txt` | Playwright run with the stub provider, 8/8 passed | live, stub |
| `50-all-tests-live.png/.txt` | `run-tests.sh`: backend 289 (98% coverage), activities 24, frontend 77; lint and typecheck clean | live |
| `51-pii-masking-tests-live.png/.txt` | 19 masking tests, including "only masked text reaches the provider" | live |
| `scans/day14/` | bandit, semgrep, pip-audit, npm audit: 0 findings | live |
