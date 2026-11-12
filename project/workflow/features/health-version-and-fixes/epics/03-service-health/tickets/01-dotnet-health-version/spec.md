# Ticket 01 · Version and uptime in the .NET services' `/health`

Feature: `health-version-and-fixes` · Epic: `03-service-health` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 11, 12, 14, 15)
- `.agents/skills/backend/SKILL.md` (CQRS, typed configuration, xUnit tests)
- `services/titration/Titration.Application/Health/GetHealthQuery.cs`, `GetHealthHandler.cs`, `services/titration/Titration.Api/Health/HealthEndpoint.cs`, `services/titration/Titration.Tests/Health/`, `services/titration/README.md` (Endpoints)
- `services/ingest/Ingest.Api/Host/HostDiagnostics.cs` (ingest's `/health`) and its tests under `services/ingest/Ingest.Tests/`
- `services/mcp/Program.cs` (`MapGet("/health")`)
- `services/titration/Dockerfile`, `services/ingest/Dockerfile`, `services/mcp/Dockerfile` (`ARG VERSION=dev`, labels only), `.github/actions/build-image/action.yml`, `infra/compose/compose.yaml` (`x-build-args`, `TITRATION_VERSION`)
- The reference shape: `curl -s https://hfs.heliossoftware.com/health` → `{"status":"ok","service":"hfs","version":"0.2.8","uptime_seconds":35159.86,"started_at":"2026-11-09T09:17:20Z","timestamp":"2026-11-09T19:03:20Z"}`

## Requirement

The `/health` of titration, ingest and mcp each gain four fields, in this order after `service`: `version` (string), `uptime_seconds` (number, seconds since the process started, with decimals), `started_at` (ISO 8601 UTC instant of the start) and `timestamp` (ISO 8601 UTC instant of the answer). The version is read once at start-up from the environment variable `TITRATION_VERSION`; when it is absent or empty the version is `dev`. Each Dockerfile turns its existing `ARG VERSION` into `ENV TITRATION_VERSION=${VERSION}` in the runtime stage so a released image reports the tag's version (`0.1.8`, without the `v`, as `release.yml` already passes it). Every existing field of the three answers stays as it is (this ticket adds, the aggregate ticket reshapes titration's).

## Acceptance

1. Given titration running with no `TITRATION_VERSION`, when `GET /health` is called, then the JSON has `"version":"dev"`, a numeric `uptime_seconds` ≥ 0, `started_at` and `timestamp` parseable as ISO 8601, and still `status`, `service`, `database`, `hfs`, `documents`, `runs`.
2. Given `TITRATION_VERSION=1.2.3` in the environment, when `GET /health` is called on any of the three services, then `"version":"1.2.3"`.
3. Given ingest and mcp, when `GET /health` is called, then the same four fields are present with their existing fields intact (`service` stays `ingest` and `titration-mcp`).
4. Given two calls ten seconds apart, when their `uptime_seconds` are compared, then the second is larger by about ten.
5. Tests: one test per service for the default `dev` and for a configured version; the field names are asserted exactly (`uptime_seconds`, `started_at`, `timestamp`, snake_case like HFS).

## Constraints

- Field names in snake_case exactly as HFS (`uptime_seconds`, `started_at`); the existing camelCase fields (`runs.workerLastTickAt`) are untouched.
- One shared way to read the version and the start instant per service (a small typed options/record, not three copies of `Environment.GetEnvironmentVariable` in handlers); the start instant is captured once at process start.
- Timestamps in UTC with the `Z` suffix, through the serializers the services already use.
- No change to the apphost in this ticket (locally the variable is absent, so `dev`).
- Rule 12: nothing new is logged.

## Out of scope

- The `services` map and `status: degraded` (ticket 03).
- The Assistant service (ticket 02).
- README changes beyond the four fields (ticket 03 rewrites the contract paragraph).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration test`, the ingest test command of `services/ingest/README.md` and `dotnet test` of `services/mcp` are green (titration and ingest tests need Docker).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
