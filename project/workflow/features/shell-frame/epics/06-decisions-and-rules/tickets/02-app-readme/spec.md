# Ticket 02 · App README

Feature: `shell-frame` · Epic: `06-decisions-and-rules` · Size: S · Depends on: `06-decisions-and-rules/01-adr-web-architecture`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: "Layers under `apps/web/src`, described in the app README")
- `AGENTS.md` (rules 13, 14: a README row per workspace; 7: root files)
- `apps/web/README.md` as it is (placeholder text plus the proxy section from `05-http-and-proxy/02-assistant-proxy`)
- `services/assistant/README.md` and `packages/ui/README.md` (tone and structure of the repo's READMEs)
- `docs/decisions/0013-web-app-architecture.md`
- `apps/web/src/` as built

## Requirement

`apps/web/README.md` describes the real application in the repo's README style: what it is (the Titration web app, the Shell and the module pages, drawn from `@helios/ui`); how to run it (`pnpm --filter @titration/web dev`, port 5174, under Aspire from `apphost/`), check, test and build it; the layers, one line per folder under `src/` (`pages/`, `shell/`, `stores/`, `services/`, `services/http/`, plus `app.config.ts`, `theme.css`, `main.tsx`); the three rules and the test that enforces them; the stores with their storage keys (`titration.theme`, `titration.shell`) and which are not persisted; the proxy (`/api/assistant`, `services__assistant__http__0`, default `http://localhost:3000`, reverse proxy in production); the theme copy rule (ADR 0012) and where fonts load; links to ADR 0013, the ui skill and the Shell module brief. It replaces the placeholder description; it keeps the line that says to read the ui skill and the module brief before writing UI.

## Acceptance

1. Given `apps/web/README.md`, when read, then it names every folder under `apps/web/src/` that exists, and names no folder that does not exist.
2. Given the README, when read, then it contains `pnpm --filter @titration/web dev`, `5174`, `check`, `test`, `build`, `titration.theme`, `titration.shell`, `/api/assistant`, `services__assistant__http__0`, `0013`, `.agents/skills/ui/SKILL.md`, `docs/design/modules/00-shell/brief.md`.
3. Given the README, when read, then the words "placeholder" and "card" from the old text are gone.
4. Given the README, when its three rules are read, then they say: pages never call the HTTP client, services never import React, only `shell/` imports `react-router`.

## Constraints

- English; the repo's README tone (short sections, one table where a table helps); no screenshots (rule 5).
- Tell the truth about what exists (rule 13); do not describe features of later tickets or other features.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The root README, the apphost README (unless a row for web is missing; then add the one row), the ui skill.

## Definition of done

- `pnpm --filter @titration/web check` is green (nothing else changes).
- No TODOs, no placeholders.
- Nothing committed; the report lists the files touched.
