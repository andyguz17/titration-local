# Ticket 02 · Service scaffold

Feature: `home-page` · Epic: `01-titration-service` · Size: L · Depends on: `01-titration-service/01-adr`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/home-page/brief.md`
- `docs/decisions/0014-titration-service.md` (from ticket 01), `0004`, `0005`, `0006`
- `AGENTS.md` (rules 2, 3, 11, 12, 13, 14, 15)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/repo-hygiene/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md` (ServiceDefaults on the second .NET service)
- `services/mcp/` (the existing .NET pattern: csproj, `Properties/launchSettings.json`, `package.json` wrapper, README)
- `services/assistant/src/health/` (shape of a health answer)

## Requirement

Create the service skeleton of ADR 0014, with no Home code yet:

- `services/ServiceDefaults/`: the Aspire service defaults project (health checks, OpenTelemetry, structured logging, service discovery), with a short README. Used by `titration`; `mcp` untouched.
- `services/titration/`: a solution with `Titration.Domain`, `Titration.Application`, `Titration.Infrastructure`, `Titration.Api` and `Titration.Tests`, project references only inward (Api → Application, Infrastructure; Infrastructure → Application; Application → Domain). Nullable on, warnings as errors.
- An in-house query dispatcher in Application (ADR 0005: no MediatR) so later handlers plug in one per query.
- `GET /health` answers 200 `{ "status": "ok", "service": "titration" }` through the CQRS slice, like the assistant's health.
- Every request logs method, path, status, duration and the `x-correlation-id` header (generated when absent and echoed in the response); no bodies, no PHI.
- Port 5162 in `Properties/launchSettings.json`; the service also honours an injected URL from Aspire.
- `package.json` named `@titration/titration` wrapping dotnet: `dev`, `build`, `check` (build with warnings as errors), `test`, `start`; picked up by the pnpm workspace and Turborepo.
- `services/titration/README.md`: purpose, port 5162, how to run and test, layer layout, link to ADR 0014.
- `Titration.Tests` (xUnit, WebApplicationFactory): health answers 200 with that body; the correlation id is echoed.

## Acceptance

1. `pnpm --filter @titration/titration build`, `check` and `test` exit 0.
2. `pnpm --filter @titration/titration dev` serves http://localhost:5162/health with 200 and `{"status":"ok","service":"titration"}`.
3. A request carrying `x-correlation-id: check-123` gets the same header back.
4. An unknown path answers 404.
5. `pnpm check` and `pnpm build` at the root stay green.

## Constraints

- .NET 10, minimal APIs, in-house dispatcher; no MediatR, no new third-party package beyond the Aspire service-defaults and OpenTelemetry packages.
- No literal URLs or secrets in code; typed configuration.
- Port 5162 (5160 is mcp; 5174 and 3000 are never used).
- Follow the existing structure; state any new pattern in the report.

## Out of scope

- Home endpoints, OpenAPI document (epic 02). Aspire line (ticket 03). Migrating `mcp` to ServiceDefaults. Databases.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; root `pnpm check` green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
