# Ticket 01 · Send turn service

Feature: `assistant-panel` · Epic: `02-ask-and-unavailable` · Size: S · Depends on: `01-dock-and-list/01-assistant-store`

## Read first

- `docs/modules/00-shell/assistant-panel/brief.md` (section "Contracts and data")
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-panel/brief.md` ("Given by the repo" row)
- `AGENTS.md` (rules 2, 9, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0013-web-app-architecture.md` (services never import React; pages never import services)
- `apps/web/src/services/http/index.ts` (`assistantHttp`, not used by this ticket)
- `apps/web/src/stores/assistant.ts` (Turn types, ticket 01-01)

## Requirement

`apps/web/src/services/assistant/` exports `sendTurn(conversationId, text, context)`, the single entry point through which the store will reach the Assistant. Until `assistant-connection` implements it, it makes no request and resolves to the unavailable result `{ status: "unavailable" }`, typed so the connection can later add `answered` (with answer body and sources) and `stopped` without changing callers. Its parameter and result types reuse the Turn context and sources types from the store module (or move them to a shared types file both import, respecting the layering).

## Acceptance

1. A unit test calls `sendTurn` and gets `{ status: "unavailable" }` without any network call (the HTTP client is not invoked).
2. `apps/web/src/shell/boundary.test.ts` passes: the service imports no React and no page.
3. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.

## Constraints

- No HTTP call, no endpoint, no environment variable.
- No logging of the text (rule 12).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Calling the service from the store (ticket 02-02); any streaming or Stop.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
