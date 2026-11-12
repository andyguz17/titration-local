# Ticket 06 · Stop a turn

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Size: M · Depends on: `01-contract-and-service/05-thinking-steps-and-sources-events`

## Read first

- `docs/decisions/0015-assistant-contract.md` (Endpoint `stop`, Events `done`, Turn `status`)
- `AGENTS.md` (rules 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/src/conversation/` (the `SendTurn` use case, the Strands adapter, `event-stream.ts`: what happens today when the response is destroyed)
- `services/assistant/README.md`

## Requirement

A running turn can be stopped and keeps what arrived.

- Use case `StopTurn` (command) at `POST /conversations/{id}/turns/{turnId}/stop`, headers `X-Organization-Id` and `X-User-Id` required. It finds the running turn in this process (a registry of running turns keyed by Organization, conversation and turn id, with an `AbortController` each) and aborts it; answers 202 `{"status":"stopped"}`. A turn id the Organization does not have, or that is not in the registry and not stored, answers 404 `turn_not_found`; a stored turn that is not running answers 409 `turn_not_running`.
- On abort the adapter stops the model call (the harness's or SDK's abort signal), the stream gets no further `thinking` or `text`, the turn is stored with `status` `stopped`, the partial `answer` and `thinking`, the steps so far, `ended_at`, and `done {status: "stopped", thinkingMs}` is sent; the `assistant.turn` line has `outcome` `stopped`. All of it within one second of the stop request.
- The client closing the stream (response destroyed) aborts the turn the same way and stores it as `stopped`; a turn interrupted by a process exit stays `pending` and is reported as such by `GET /conversations/{id}`.
- The README documents the endpoint and the two outcomes.

## Acceptance

1. E2e with the harness stubbed to emit a `text` delta every 100 ms for 5 seconds: a stop request after 300 ms answers 202; the stream ends with `done` `{"status":"stopped"}` within one second; the stored turn has `status` `stopped` and an answer of 2 to 5 deltas.
2. Stopping the same turn again answers 409 `turn_not_running`; stopping an unknown id answers 404 `turn_not_found`; stopping with another `X-Organization-Id` answers 404.
3. Destroying the client response mid-stream stores the turn as `stopped` (e2e).
4. `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.

## Constraints

- Handler `StopTurn`; thin controller; errors `{code, message, correlationId}`.
- No text in logs.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The web side of Stop (epic 02); multi-process registries.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
