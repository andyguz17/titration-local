# Ticket 01 · Templates from the service

Feature: `analysis-one-shot` · Epic: `02-honest-start` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md`, section Analyses (the `/analyses` routes, OpenAPI operation ids, error envelope) and the OpenAPI section
- `docs/decisions/0015-openapi-contract-titration-web.md`
- `services/titration/Titration.Domain/Analyses/AnalysisTemplate.cs`, `Titration.Application/Analyses/CreateAnalysisFromTemplate/`, `Titration.Api/Analyses/AnalysesEndpoints.cs`
- `services/mcp/Titration/LibraryTools.cs` (`titration_create_analysis_from_template`)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-one-shot/brief.md` (decision 3) and GitHub issue #56

## Requirement

Templates are something an Organization has, not something the product ships. The service answers `GET /analyses/templates` with `{ "items": [] }` for an Organization that has none, which is every Organization today: there is no storage and no way to create one yet (issue #56). Each item, when one exists later, carries at least `id`, `name` and `description`; the response schema is in the OpenAPI document with operation id `ListAnalysisTemplates`.

The built-in Tests Pending at Discharge template is no longer offered: `POST /analyses/from-template` with `template: "tpad"` (or any other id) answers 404 `template-not-found` with the standard error envelope; the handler keeps validating its body as before. Code that only served the built-in template and is now unreachable is removed (definition of done); the `from-template` route, its command and its OpenAPI operation remain, so a template created later can be used. The MCP tool `titration_create_analysis_from_template` keeps its name and answers the service's 404 as its error text. The README describes the new route and the 404.

## Acceptance

1. Given the service running, when `GET /analyses/templates` is sent with `X-Organization-Id: northgate-health`, then it answers 200 `{ "items": [] }`.
2. Given the same, when `POST /analyses/from-template` is sent with an `Idempotency-Key` and `{ "template": "tpad", "title": "T", "periodStart": "2026-01-01", "periodEnd": "2026-03-31", "serviceLine": "All" }`, then it answers 404 with `code` `template-not-found`.
3. Given the same request without `Idempotency-Key`, then it answers 400 `idempotency-key-required` as before.
4. `GET /openapi/v1.json` lists `ListAnalysisTemplates` and still lists `CreateAnalysisFromTemplate`.
5. `pnpm --filter @titration/titration test` is green; the MCP tests are green.

## Constraints

- Error envelope `{ code, message, correlationId }`; every key starts with `organization_id` if any table is added (none is expected here).
- Vocabulary: template, analysis, Organization; the item fields are plain nouns.
- No seed, no migration that inserts a template.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Storing or creating templates (issue #56).
- The web page (ticket 03) and the sample analyses (ticket 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration build` regenerates the OpenAPI document; `pnpm --filter @titration/titration test` is green; `dotnet test` for `services/mcp` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
