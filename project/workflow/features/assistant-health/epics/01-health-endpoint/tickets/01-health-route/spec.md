# Ticket 01 · Health route

Feature: `assistant-health` · Epic: `01-health-endpoint` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0005-cqrs-and-clean-boundaries.md`
- `services/assistant/README.md`
- `services/assistant/src/app.module.ts`, `services/assistant/src/app.controller.ts`, `services/assistant/test/app.e2e-spec.ts` (existing structure and test style)

## Requirement

The assistant service exposes the query `GetHealth`: `GET /health` returns HTTP 200 with the JSON body `{ "status": "ok", "service": "assistant" }`. The existing `GET /` keeps answering `Hello World!`.

## Acceptance

1. Given the service runs, when a client requests `GET /health`, then the status is 200 and the body is exactly `{"status":"ok","service":"assistant"}` with `Content-Type` `application/json`.
2. Given the service runs, when a client requests `GET /`, then the status is 200 and the body is `Hello World!`.
3. A unit test covers the health handler and an end-to-end test covers the route; `pnpm --filter @titration/assistant test` and `test:e2e` pass.

## Constraints

- New feature folder `services/assistant/src/health/` with the module, the controller and the query handler; register the module in `app.module.ts`. Do not add the route to `app.controller.ts`.
- The body is a typed, readonly object; no class with decorators is needed for a two-field response.
- No log line on the happy path. No new dependency.
- English identifiers and comments; a comment only where the code cannot say why.

## Out of scope

- Dependency health, version numbers, Aspire wiring, deleting the hello-world scaffold.

## Definition of done

- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` green.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
