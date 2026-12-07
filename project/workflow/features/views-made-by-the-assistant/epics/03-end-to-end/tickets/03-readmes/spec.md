# Ticket 03 · READMEs say how views are read, made and found

Feature: `views-made-by-the-assistant` · Epic: `03-end-to-end` · Size: S · Depends on: `02-view-door/03-create-view-tool`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `docs/decisions/0037-views-made-by-the-assistant.md` (the decision this feature builds)
- `services/titration/README.md`: "HFS", "The views seam", the `Analyses__*` options table, "Contract"
- `services/mcp/README.md`, "Tools" table (its HFS row lists one of three tools today)
- `packages/fhir-load/README.md` (commands)
- `apphost/README.md` (ports)
- AGENTS.md rule 13

## Requirement

The READMEs tell the truth after this feature. titration: the three operations, that the service now writes ViewDefinitions into HFS and when, that the kept catalog is forgotten on a create, the two new options. mcp: the three tools, and the HFS row lists the three `hfs_*` tools that exist. fhir-load: the `load` example uses HFS's port on Aspire (5170), not HIE's (5171) (issue #430).

## Acceptance

1. `services/titration/README.md` names `GetDataShape`, `GetResourceShape` and `CreateView` with their routes, says a view is written only through `CreateView`, and has a row for `Analyses__ShapeSampleSize` and `Analyses__ShapeValuesPerElement` with their defaults.
2. Its "HFS" section no longer says the service only reads HFS or that nothing but the code catalog is kept, where those sentences are no longer true.
3. `services/mcp/README.md` lists `titration_get_data_shape`, `titration_get_resource_shape`, `titration_create_view`, and its HFS row lists `hfs_list_view_definitions`, `hfs_get_view_definition`, `hfs_run_sql`.
4. `packages/fhir-load/README.md` shows `--url http://localhost:5170` in its `load` command and nowhere `5171` as HFS.

## Constraints

- Short and current; a sentence that the code already says is not added; link ADR 0037 instead of restating it.
- No README outside those three is changed.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A changelog of the feature.
- Docs under `docs/` (the ADR already rides on this branch).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization id and the ids of the flow; no protected health information, no value read from a resource, no secrets.
- Nothing committed; the report lists the files touched.
