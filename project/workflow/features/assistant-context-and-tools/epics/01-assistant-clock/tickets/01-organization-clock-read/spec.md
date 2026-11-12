# Ticket 01 · Organization clock read

Feature: `assistant-context-and-tools` · Epic: `01-assistant-clock` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-context-and-tools/brief.md`
- `docs/decisions/0014-titration-service.md`, section "Development Organization configuration"
- `services/titration/Titration.Application/Organizations/OrganizationClock.cs` (`OrganizationSnapshot`) and `IOrganizationSettings.cs`
- `services/titration/Titration.Api/Home/HomeEndpoints.cs` and `Titration.Application/Home/ListUpcomingQuery.cs` (an existing read that carries the clock fields)
- `services/titration/Titration.Api/Organizations/RequestOrganizationContext.cs` (how the Organization is resolved)
- `services/titration/Titration.Tests/Home/OpenApiDocumentTests.cs` (the OpenAPI guard)
- `services/titration/README.md` (endpoint list and the clock paragraph)

## Requirement

Titration offers the use case "Get Organization clock": `GET /organization/clock` answers the clock of the caller's Organization and nothing else, built from the same `OrganizationSnapshot` the Home and Sources reads use. It is the cheapest way for another service to learn the Organization's zone and the service's current time; it reads no database and no engine.

## Acceptance

1. `GET /organization/clock` with `X-Organization-Id: northgate-health` answers 200 with a JSON object that has exactly the properties `timeZone`, `observedAt` and `dayEndsAt`, in the same formats as the same fields of `GET /home/upcoming`; `timeZone` is "America/Chicago".
2. The same request without the `X-Organization-Id` header, or with an unknown Organization id, answers with the same status and error `code` that `GET /home/upcoming` gives in that case.
3. The OpenAPI document served at `/openapi/v1.json` lists the path `/organization/clock` and its response schema; the OpenAPI guard test covers the three clock fields of this read.
4. `services/titration/README.md` lists the read where it lists the others and says who uses it (the Assistant, for its turn context).

## Constraints

- Query and handler follow the existing CQRS structure of `Titration.Application`; the endpoint is a thin mapping in `Titration.Api` (rule 11).
- Vocabulary: Organization, never tenant (rule 9).
- No change to any existing read or DTO; the web's generated client may gain the new path and nothing else.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A persisted time zone setting or any Admin work.
- An MCP tool for the clock.
- Using the read from the web.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; `pnpm --filter @titration/web check` is green (it regenerates the client).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
