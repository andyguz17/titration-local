# Ticket 04 · The web's `/health` is the stack's

Feature: `health-version-and-fixes` · Epic: `03-service-health` · Size: S · Depends on: `03-service-health/03-aggregate-health`

## Read first

- `AGENTS.md` (rules 1, 2, 14, 15)
- `.agents/skills/ui/SKILL.md` (the dev proxy section, if any) and `.agents/skills/repo-hygiene/SKILL.md` (images and compose)
- `apps/web/Caddyfile` (`respond /health "ok" 200` "Compose healthchecks need an answer that does not depend on any upstream being up"; the `handle_path /api/titration/*` route)
- `apps/web/vite.config.ts` (the `/api/titration` proxy entry and `answerUnavailable`)
- `infra/compose/compose.yaml` (the web service's `healthcheck`, `wget 127.0.0.1/health`, around line 241)
- `.github/workflows/release.yml` and `RELEASING.md` line 79 (the image smoke tests: which URL they call on the web image)
- `docs/decisions/0023-ci-release-and-compose-stack.md` decision 2 ("the web answers `GET /`")

## Requirement

`GET /health` on the web's address answers titration's aggregate: Caddy forwards `/health` to `{$TITRATION_URL}/health` (same upstream as `/api/titration/*`, same `answerUnavailable`-style 503 when titration is down), and the dev server proxies `/health` to the titration target the same way, so http://localhost:5274/health works locally. The web container's own liveness no longer depends on titration: its compose `healthcheck` and the release smoke test call `GET /` (the app's page), as ADR 0023 already states for the web. The Caddy comment explains the split in one line.

## Acceptance

1. Given the dev stack, when `curl http://localhost:5274/health` is called, then 200, JSON, `"service":"titration"` and a `services` map (the same body as `http://localhost:5262/health`).
2. Given the Caddyfile, when read, then `/health` is a reverse proxy to the titration upstream and there is no `respond /health "ok"`.
3. Given compose, when the web service's healthcheck is read, then it calls `/` (or `/index.html`), not `/health`; the release smoke test for the web image does the same.
4. Given titration down (unit-level or a dev run without titration), when `/health` is called on the web, then 503, never a 200 with "ok".

## Constraints

- Keep `/api/titration/internal` and the other denials untouched; `/health` is a new route before `handle`.
- The compose stack must still become healthy without any upstream (web healthcheck on `/`).
- No change to titration.

## Out of scope

- Any UI.
- Health of HIE, CDS or HFS routes.

## Definition of done

- `pnpm --filter @titration/web check` and `test` are green; `docker compose -f infra/compose/compose.yaml config` parses.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
