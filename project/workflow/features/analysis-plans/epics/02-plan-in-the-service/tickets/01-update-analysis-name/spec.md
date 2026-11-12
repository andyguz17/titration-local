# Ticket 01 · Update analysis name

Feature: `analysis-plans` · Epic: `02-plan-in-the-service` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (decision 5)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (`PUT /{id}/parameters`), `services/titration/Titration.Application/Analyses/SetParameters/`, `services/titration/Titration.Application/Analyses/NewAnalysisDetails.cs` ("Name is required"), `services/titration/README.md`
- `services/mcp/Titration/LibraryTools.cs` (`titration_set_parameters`), `services/mcp/README.md`
- `apps/web/src/stores/analyses.ts` and `apps/web/src/services/analyses/index.ts` (the web consumer of the parameters update)

## Requirement

The existing update of an analysis is extended so its name travels through the same path as its parameters. No title-only endpoint.

- `services/titration`: the `SetParameters` use case becomes `UpdateAnalysis`: route `PUT /analyses/{id}` with body `{ name?, periodStart?, periodEnd?, serviceLine? }`, every field optional, at least one present (400 `validation-failed` otherwise). `name` is trimmed, non-empty (400 `validation-failed` with message "Name is required") and at most 120 characters. The period fields keep their current rules (both or neither). The response is the whole analysis as today. The old route `PUT /analyses/{id}/parameters` is removed and every caller updated. Allowed in every lifecycle state the parameters update allows today. One log line per update with the Organization id, the analysis id and which fields changed; never the name itself.
- `services/mcp`: `titration_set_parameters` becomes `titration_update_analysis` (`ReadOnly = false`), input `{ analysisId, name?, parameters? }`, description "Updates the name and the period or service line of an analysis; the same as editing the head of the analysis". `line`: "Renamed to <name>" when the name changed, "Parameters updated" otherwise, both when both. The skill `tool-choice` and the page skills that name `titration_set_parameters` are updated.
- `apps/web`: the store action that changed parameters calls the new route; nothing else changes in the page.
- The OpenAPI document and the generated clients follow.

## Acceptance

1. Given `pending-by-weekday`, when `PUT /analyses/pending-by-weekday` with `{"name":"Pending by weekday v2"}`, then 200 with `"name":"Pending by weekday v2"` and `GET` agrees; the parameters are unchanged.
2. Given the same with `{"name":"   "}`, then 400 `validation-failed` with "Name is required"; with `{}`, then 400 `validation-failed`.
3. Given `{"periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"All"}`, then 200 and the parameters changed, the name unchanged.
4. Given `PUT /analyses/pending-by-weekday/parameters`, then 404 (the route no longer exists).
5. Given the Assistant on Home asked "Use titration_update_analysis to rename analysis pending-by-weekday to 'Pending by weekday v3'", then the stream has `tool.started` for `titration_update_analysis` with a `tool.finished` line "Renamed to Pending by weekday v3" and `GET /analyses/pending-by-weekday` has that name.
6. Given `GET /capabilities`, then `titration_set_parameters` is absent and `titration_update_analysis` present.

## Constraints

- One update path for the analysis head (decision 5). No new endpoint besides the renamed one.
- Every caller of the parameters update across the repo is found and updated (rule 2); the report lists them.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The editable title in the page (epic 04 ticket 03).
- Renaming through the Plan (ticket 02 instructs the orchestrator; this ticket only provides the tool).

## Definition of done

- Tests for the new behaviour pass (titration handler and endpoint tests, MCP tool tests, web store test) and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/mcp check` and `test`, `pnpm --filter @titration/web check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
