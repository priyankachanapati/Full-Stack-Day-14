# Day 14 – AI usage log

Accurate record of which tool did what. Tools used: **Claude Code** (Anthropic, model Claude Opus 5.5) as the
implementation agent; **Groq** (`openai/gpt-oss-20b`) as the LLM provider inside the application and activities.
Cursor and OpenCode were not used on Day 14 (the FS06 activities and lab do not name them).

| Date (2026-12-02) | Who / tool | What happened |
|---|---|---|
| Start | Learner | Asked Claude Code to implement Day 14 from the Day 13 project, autonomously, with honest evidence. |
| Credentials | Learner (decision) | Provided only a Groq key (free tier) and decided that Groq replaces Anthropic/OpenAI for every live call; Anthropic/OpenAI stay as documented comparisons. |
| Inspection and plan | Claude Code | Read the curriculum rows A127–A135, the Day 13 code and rules; found that tickets had no category and proposed adding one. |
| Backend | Claude Code | Wrote the AI package (provider, masking, triage, chat, logging), migration, routes, schemas, prompts and 115 new backend tests (289 in total); extended the authorization matrix and OpenAPI contract. |
| Activities | Claude Code | Wrote the activity scripts and 24 offline tests. |
| Frontend | Claude Code | Wrote the triage panel, assistant page, hooks, services and 24 new frontend tests. |
| End-to-end | Claude Code | Wrote 5 Playwright tests, a local stub provider and the multi-API Playwright setup. |
| Evaluation data | Claude Code (draft) | Wrote the 20 synthetic tickets and their expected labels; committed before the first run. **Learner review of the labels is pending.** |
| Live runs | Claude Code | Ran the activities, the 20-ticket evaluation and the real-provider end-to-end run with the learner's key (key never printed). |
| Corrections found while running | Claude Code | (1) Python buffering put error lines before headers in two logs: recaptured unbuffered. (2) The first sync stream used all 600 tokens for reasoning and printed nothing: set `reasoning_effort="low"` and a larger limit; the failed run is kept as evidence 16b. (3) Groq streams too fast for screen frames: per-piece arrival times are recorded instead. |
| Evaluation | Claude Code | Ran run-1 once, paced for the 8,000 tokens/minute free-tier limit: 18/20 correct, 20/20 valid. Prompt and labels were not changed after seeing the results. |
| Prompt v2 | Claude Code | The real chat answer showed raw Markdown; added `chat-v2.md` (plain text) instead of editing `chat-v1.md`, and kept the v1 screenshot as evidence 34b. |
| Merge | Learner (decision) | Asked for the pull request to be merged. |

Not done by AI and still open for the learner: watching the videos, reviewing the labels and this document,
the LMS knowledge check, the walkthrough/demo, LMS submission and the reviewer's scoring.
