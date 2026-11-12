# Ticket 01 · The prompts store and the run endpoint

Feature: `analysis-versions` · Epic: `05-ai-summary-of-changes` · Size: M · Depends on: none

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` (the feature folder's `brief.md` decisions 8 to 10)
- `AGENTS.md` (rules 1, 2, 8, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md` (NestJS section, vitest, structured logs)
- `services/assistant/README.md` (Configuration, Catalog, Database, structure)
- `services/assistant/migrations/0005_commands.sql` (the product-defaults pattern), `src/conversation/get-catalog/`, `src/conversation/infrastructure/` (the PostgreSQL stores and the model client the harness uses), `src/config/`
- `services/assistant/test/` (the HTTP tests)

## Requirement

The Assistant stores prompts and runs one without a Conversation.

Migration `0007_prompts.sql`: table `prompts (organization_id, id, label, model, instructions, max_output_tokens, created_at)`, primary key `(organization_id, id)`; rows with `organization_id` `*` are the read-only product defaults, an Organization row replaces the default of the same `id`. Insert the default `version-change-summary`: label "Summary of a version's changes", model `claude-haiku-5-5`, `max_output_tokens` 1024, and these instructions:

> You summarise what changed in one version of a data analysis. You receive JSON with the analysis title and a list of blocks; each block has `blockId`, `type`, `title`, `change`, `facts` and `diff` (lines with `kind` added, removed or same). For every block write exactly one sentence of at most 140 characters that states what the code or text now does differently. Describe only what the diff shows; never guess the purpose or the effect on results. For an added block say what it computes or shows; for a removed block say what is gone. Answer with JSON only: `{"blocks":[{"blockId":"…","summary":"…"}]}`, one entry per block, in the same order, nothing else.

`POST /prompts/{id}/run`, headers `X-Organization-Id` and `X-User-Id`, body `{ "input": object | string }` (serialised input at most 50,000 characters) → 200 `{ "output": string, "model": string, "usage": { "inputTokens": number, "outputTokens": number }, "durationMs": number }`. One model call with the prompt's instructions as the system prompt and the input as the only user message, no tools, no thinking, no Conversation stored; `max_tokens` from the row. Errors as JSON: 400 `missing_header`, 400 `invalid_body`, 404 `prompt_not_found`, 503 `assistant_unavailable` (no model key), 503 `prompt_store_unavailable` (database down), 502 `model_error` (the model call failed, with the failure class in `message`: `authentication`, `rate_limited`, `model_error`, `refusal`, `network`). A refusal from the model is 502 `model_error` with `message` "refusal". Timeout 60 seconds → 504 `model_timeout`.

Log one `assistant.prompt_run` JSON line per call: `promptId`, `organizationId`, `userId`, `model`, `inputTokens`, `outputTokens`, `durationMs`, `outcome`; never the input or the output.

`GET /capabilities` and the README document the endpoint and the table.

## Acceptance

1. Given the Assistant with its database and a model key, `POST /prompts/version-change-summary/run` with the sample input of the epic's S1 answers 200 with `output` parseable as JSON whose `blocks[0].blockId` is "b1" and whose `summary` is a non-empty string of at most 140 characters; `model` starts with `claude-haiku`; `usage` tokens are positive.
2. `POST /prompts/nope/run` answers 404 `prompt_not_found`; a body without `input` answers 400 `invalid_body`; a call without `X-Organization-Id` answers 400 `missing_header`.
3. Without `ANTHROPIC_API_KEY` the call answers 503 `assistant_unavailable` and no model call is made; with the database down, 503 `prompt_store_unavailable`.
4. The log line `assistant.prompt_run` appears once per call with the fields above and no text.
5. `services/assistant/README.md` describes the endpoint, the error codes and the `prompts` table.

## Constraints

- The migration is append-only like the others; product defaults are never written after insert.
- The model call goes through the same client and settings the harness already uses (one key, one place); no second SDK wiring.
- English in every file; the instructions above verbatim.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Titration's call (ticket 02); any web change; an endpoint to create or edit prompts.

## Definition of done

- Unit tests for the store, the validation and the run use case with a fake model, plus an HTTP test for the 200 and each error pass; the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
