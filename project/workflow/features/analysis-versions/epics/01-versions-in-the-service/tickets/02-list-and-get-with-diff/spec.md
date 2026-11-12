# Ticket 02 · List and read versions with the diff

Feature: `analysis-versions` · Epic: `01-versions-in-the-service` · Size: M · Depends on: `01-versions-in-the-service/01-versions-schema-and-save`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `0015-openapi-contract.md`
- `services/titration/Titration.Application/Analyses/Versions/` (ticket 01)
- `services/titration/Titration.Application/Analyses/Runs/ListRuns.cs`, `GetRun.cs` (the list and detail shape to mirror)
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs`

## Requirement

Use cases `ListAnalysisVersions` and `GetAnalysisVersion`. They read what ticket 01 stored; nothing is computed on read.

- `GET /analyses/{id}/versions` → `{ "versions": [...], "latest": number | null, "publishedVersion": number | null }`, newest first (numeric order). Each item: `{ number, message, savedBy, savedAt, published, publishedAt, restoredFrom, runCount, changes: { added, changed, removed, unchanged }, summary: { status } }`. `runCount` is the number of runs whose `version` equals the number (0 until ticket 04).
- `GET /analyses/{id}/versions/{number}` → `{ number, message, savedBy, savedAt, published, publishedAt, restoredFrom, previous: number | null, blocks: [{ id, position, type, title, language, code, inDocument }], changes: { summary: { added, changed, removed, unchanged }, blocks: [{ blockId, type, title, change, facts, factLine, summary, diff }] }, summary: { status, model, inputTokens, outputTokens, updatedAt }, runs: [{ id, status, trigger, triggeredBy, startedAt, finishedAt }] }`. `changes.blocks` is ordered by the position in the new version, removed blocks last; unchanged blocks are included with empty `facts` and `diff`. `runs` lists the runs of that version, newest first (empty until ticket 04).
- Errors: 404 `analysis_not_found`, 404 `version_not_found` (also for a malformed number such as `abc` or `1`).
- The OpenAPI document describes both routes.

## Acceptance

1. Given an analysis with no versions, `GET /versions` answers 200 with `versions: []`, `latest: null`, `publishedVersion: null`.
2. Given versions 0.1 and 0.2 (0.2 changed block b1 by one added line), `GET /versions` lists 0.2 then 0.1; `GET /versions/0.2` has `previous` "0.1", `changes.blocks` with b1 `change` "changed", `facts` `["Code changed · +1 −0 lines"]`, `factLine` "Code changed · +1 −0 lines", `summary` null and a `diff` whose only `added` entry has `text` "-- grouped by week"; every other block `unchanged` with empty `facts` and `diff`.
3. `GET /versions/0.1` has `previous` null and every block `added` with `diff` entries all `added`.
4. `GET /versions/9.9` and `GET /versions/abc` answer 404 `version_not_found`; an unknown analysis answers 404 `analysis_not_found`.
5. Given the seeded `tests-pending-at-discharge`, `GET /versions` lists one version 1.0 with `published` true, and `GET /versions/1.0` returns nine blocks.
6. The OpenAPI document describes both routes with the fields above.

## Constraints

- Read-only: no write, no recomputation of the comparison.
- Response field names exactly as above; the web generates its types from the OpenAPI document.
- Feature folders `ListAnalysisVersions/` and `GetAnalysisVersion/` under `Titration.Application/Analyses/Versions/`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Restore (ticket 03); runs recording the version (ticket 04).
- Any web change.

## Definition of done

- Tests for the list order, the detail shape, the 404s and the seeded version pass; the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
