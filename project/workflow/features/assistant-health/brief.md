# Assistant service health endpoint

Slug: `assistant-health` · Created: 2026-10-19 · Branch: `feat/assistant-health`

## Request

Smoke test of the local delivery workflow with a real, small, useful change: the assistant service must expose `GET /health`, which AGENTS.md rule 14 requires of every workspace under Aspire and which the NestJS scaffold does not have yet.

## Understanding

Anyone, including the Aspire dashboard, can ask the assistant service whether it is up and get a short, stable answer. Nothing else about the service changes.

## Scope

In:
- `GET /health` on the assistant service answers 200 with a small JSON body saying the service is up.

Out:
- Dependency checks (database, FHIR server): the service has no dependencies yet.
- Registering the endpoint in `apphost/apphost.cs`: the assistant is already registered there; the health URL is a later Aspire change.
- Removing the generated hello-world controller.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Body shape | `{ "status": "ok", "service": "assistant" }` | Stable, no version string to keep in sync, matches what Aspire health checks need |
| 2 | Where it lives | Its own feature folder `src/health/`, not in the hello-world controller | AGENTS.md rule 11: features grouped in folders, one handler per query |
| 3 | Logging | None on the happy path | A health probe every few seconds must not fill the log |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/assistant` | New endpoint | `services/assistant/README.md`, `.agents/skills/backend/SKILL.md`, `docs/decisions/0005-cqrs-and-clean-boundaries.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-health-endpoint` | The service answers a health probe | 1 |

## Design gaps recorded

None.

## Open questions

None.
