# Ticket 02 · Correlation id and turn logs

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Size: M · Depends on: `01-contract-and-service/01-contract-adr`

## Read first

- `docs/decisions/0015-assistant-contract.md` (Headers, Errors, Logs)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-connection/brief.md`
- `AGENTS.md` (rules 2, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`
- `services/assistant/src/conversation/send-message/` (controller, request validation, event stream), `services/assistant/src/conversation/infrastructure/logger-assistant-telemetry.ts`, `services/assistant/src/health/`
- `services/assistant/test/` (the end-to-end tests that cover headers and errors today)

## Requirement

Every request to the service carries a correlation id, and every turn ends with one structured line.

- A NestJS middleware or interceptor reads `X-Correlation-Id`; when absent or empty it generates one (UUID). The id is available to handlers and the logger for the whole request, and is set as the `X-Correlation-Id` response header on every response, streaming ones included.
- Every JSON error body the service produces gains `correlationId` (the existing `{code, message}` becomes `{code, message, correlationId}`), on every existing endpoint. The SSE `error` event keeps its shape.
- One `assistant.turn` JSON log line per turn, written when the turn ends however it ends, with `correlationId`, `organizationId`, `conversationId`, `turnId` (today: the id of the stored Assistant reply, or the user message id when there is no reply; ticket 04 switches it to the turn id), `command` `null`, `durationMs`, `thinkingMs` `0`, `outcome` (`answered` when `done` was sent, `failed` otherwise), `errorCode` when failed. The existing `assistant.model_call` and `assistant.tool_call` lines gain `correlationId`.
- No log line, at any level, contains the question text, the reply text or any body field other than ids and counts. The e2e test asserts it on a captured logger.
- `services/assistant/README.md` documents the header, the error shape and the `assistant.turn` line.

## Acceptance

1. `POST /conversations/x/messages` without `X-Organization-Id` and with `X-Correlation-Id: corr-1` answers 400 with body `{"code":"missing_header","message":...,"correlationId":"corr-1"}` and the response header `X-Correlation-Id: corr-1`.
2. The same request without `X-Correlation-Id` answers 400 with a non-empty `correlationId` that equals the response header.
3. `GET /health` and `GET /capabilities` answer with the `X-Correlation-Id` response header.
4. A completed turn (e2e with the harness stubbed as the existing tests do) logs exactly one `assistant.turn` line with the fields above and `outcome` `answered`; a turn whose model call fails logs one with `outcome` `failed` and `errorCode`; neither line, nor any other, contains the text sent.
5. `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.

## Constraints

- Logs are structured JSON lines through the existing Nest logger (rule 12); no new logging dependency.
- Keep the existing endpoints and event names; this ticket adds, it does not rename (backend skill).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- New endpoints, the `turns` table, Stop, the catalog.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
