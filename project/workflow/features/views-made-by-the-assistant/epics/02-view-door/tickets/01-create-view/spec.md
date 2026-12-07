# Ticket 01 · Save a view in HFS through one command

Feature: `views-made-by-the-assistant` · Epic: `02-view-door` · Size: L · Depends on: `01-data-shape/01-resource-counts`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `docs/decisions/0037-views-made-by-the-assistant.md` (the decision this feature builds)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0014-titration-service.md`, points 4 and 8
- `services/titration/Titration.Application/Analyses/WriteCalculation/` and its endpoint in `Titration.Api/Analyses/AnalysesEndpoints.cs` (a write with the 422 `problems` contract to copy)
- `services/titration/Titration.Infrastructure/Hfs/HfsCalls.cs`, `HfsAnalysisDataSource.cs`, `HfsViewCatalog.cs`
- `packages/fhir-load/README.md`, section "The views" (the convention a view follows) and `infra/compose/seed/views.json` (what a stored ViewDefinition looks like)
- `services/titration/README.md`, section "Contract" (how `Idempotency-Key` is used by the existing POSTs)

## Requirement

Command `CreateView`: `POST /analyses/views` with `{ definition }`, a ViewDefinition. It is the only way a view is written: it checks the definition, saves it in the Organization's HFS marked as made by the Assistant, and answers the view as `GET /analyses/views` lists it. This is the first time titration writes a resource into HFS.

## Acceptance

1. Given a valid definition for a resource type that holds data and a name nothing uses, then 201 with the view (same shape as an item of `GET /analyses/views`), and HFS holds a ViewDefinition with that `name`, `url` `http://titration.helios/views/<name>`, `status` `active` and a `meta.tag` with system `http://titration.helios/tags` and code `made-by-assistant`.
2. `GET /analyses/views` lists the view right after the 201.
3. A definition that is not a ViewDefinition, has no `name`, `resource` or `select`, has a `name` that is not lower snake_case (letters, digits, underscores, starting with a letter), or a column without `description`, answers 422 with a problem `invalid-definition` that says which.
4. A `name` equal to the name of an existing view (ViewDefinition or SQL view) or to the name of a column of an existing view answers 422 `name-taken`; nothing in HFS changes. An existing view is never replaced.
5. A `resource` that holds no resource in the Organization's HFS answers 422 `no-data`.
6. A definition HFS cannot answer (one row asked through it fails) answers 422 `not-answerable` with HFS's reason in safe words, and no ViewDefinition of that name stays in HFS.
7. Repeating a request with the same `Idempotency-Key` behaves as the other POSTs of the service do; the OpenAPI document lists `CreateView`.

## Constraints

- One handler named `CreateView`; the write goes through the application port and the HFS adapter with the Organization as tenant; `services/mcp` gains no call to HFS.
- Authorization today is the Organization of the request context, as in every other write; no role check is invented.
- The definition is stored as sent plus the `url`, `status` and tag; `id` is derived from the name the way the seeded views do, so a second create of the same name cannot overwrite (create-only).
- Logs: Organization id, user id, view name, resource type, outcome and duration. Never the definition's `where` or `constant` values.
- HFS failures map to the service's existing failure answers, not to a 500 with HFS's body.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Forgetting the kept catalog and profiling (ticket 02).
- Updating or deleting a view.
- Saving `Library` resources (SQL views, queries).
- Refusing `where` or `constant`: a view may use everything a ViewDefinition can (briefing decision 4).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization id and the ids of the flow; no protected health information, no value read from a resource, no secrets.
- Nothing committed; the report lists the files touched.
