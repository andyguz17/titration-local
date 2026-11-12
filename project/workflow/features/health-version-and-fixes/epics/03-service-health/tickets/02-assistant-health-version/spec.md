# Ticket 02 · Version and uptime in the Assistant's `/health`

Feature: `health-version-and-fixes` · Epic: `03-service-health` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 11, 12, 14, 15)
- `.agents/skills/backend/SKILL.md` (NestJS: typed configuration, vitest `*.spec.ts`, e2e under `test/`)
- `services/assistant/src/health/get-health.query.ts`, `get-health.handler.ts`, `get-health.handler.spec.ts`, `services/assistant/test/health.e2e-spec.ts`, `services/assistant/src/config/app-config.ts`
- `services/assistant/Dockerfile` (`ARG VERSION=dev`, label only), `services/assistant/README.md` (health section)
- `apps/web/src/services/assistant/assistant.contract.ts` (`AssistantHealth`, lines around 200: the web reads this body for its reconnect probe; adding fields must not break it)
- The reference shape: `{"status":"ok","service":"hfs","version":"0.2.8","uptime_seconds":35159.86,"started_at":"…Z","timestamp":"…Z"}`

## Requirement

The Assistant's `GET /health` gains `version`, `uptime_seconds`, `started_at` and `timestamp` after `service`, with the same meaning and naming as the .NET services (ticket 01): the version from `TITRATION_VERSION` through the typed `AppConfig`, `dev` when absent or empty; the start instant captured once when the application starts; UTC ISO 8601 instants. The Dockerfile sets `ENV TITRATION_VERSION=${VERSION}` in the runtime stage. Every existing field (`model`, `tools`, `toolCount`, `database`) stays.

## Acceptance

1. Given the service running without `TITRATION_VERSION`, when `GET /health` is called, then `"version":"dev"`, numeric `uptime_seconds`, ISO `started_at` and `timestamp`, and the existing fields are intact.
2. Given `TITRATION_VERSION=1.2.3`, when `GET /health` is called, then `"version":"1.2.3"`.
3. The handler spec covers the default and the configured version; the e2e health test asserts the four fields' presence and types.
4. The web's existing `AssistantHealth` type still describes a valid subset of the answer (no web change needed; state it in the report).

## Constraints

- snake_case field names exactly as HFS; the existing camelCase fields (`toolCount`) are untouched.
- Rule 12: nothing new is logged.
- No change to the apphost.

## Out of scope

- The aggregate (ticket 03); titration probes the Assistant, the Assistant probes nobody.
- Any change in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
