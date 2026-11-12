# Ticket 03 · Restore a version

Feature: `analysis-versions` · Epic: `01-versions-in-the-service` · Size: M · Depends on: `01-versions-in-the-service/02-list-and-get-with-diff`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Analyses/Versions/` (tickets 01 and 02)
- `services/titration/Titration.Application/Analyses/AddBlock.cs`, `DeleteBlock.cs`, `MoveBlock.cs` (how blocks are written today)
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs`

## Requirement

Use case `RestoreAnalysisVersion`. `POST /analyses/{id}/versions/{number}/restore`, `Idempotency-Key` required, empty body → 201 with the new version in the shape of `POST /versions`. It:

1. Replaces the analysis's blocks with the snapshot of the chosen version: same ids, positions, types, titles, languages, code and Document flags; blocks that exist now but not in the snapshot are removed; blocks in the snapshot that were removed since are created again with their original ids. Clinical draft marks and stored results of blocks that survive are kept.
2. Creates the next version `x.(y+1)` from the restored blocks with message `Restored from {number}` and `restoredFrom` set, compared against the previous latest version the way Save version compares (so the stored facts describe the way back).
3. Leaves every existing version untouched.

Errors: 404 `analysis_not_found`, 404 `version_not_found`, 409 `analysis_deprecated` (the state arrives in epic 03). Restoring the latest version is allowed and yields a version with zero changes and `summary.status` `skipped`.

Log `Analysis {AnalysisId} restored version {RestoredFrom} as version {Version}`.

## Acceptance

1. Given versions 0.1 (original code) and 0.2 (block b1 with an added line), when `POST /versions/0.1/restore` is sent, then 201 with `number` "0.3", `message` "Restored from 0.1", `restoredFrom` "0.1", `changes.changed` 1; `GET /analyses/{id}` shows b1 with the code of 0.1; `GET /versions` lists 0.3, 0.2, 0.1 and `GET /versions/0.2` is unchanged.
2. Given a block deleted after 0.1 (`DELETE /blocks/{blockId}`), when 0.1 is restored, then the block exists again with its id and position and the new version's facts for it read `Added · N lines`.
3. `GET /versions/0.3` has `diff` entries for b1 with one `removed` line `-- grouped by week`.
4. `POST /versions/7.7/restore` answers 404 `version_not_found`; the same `Idempotency-Key` twice creates one version.

## Constraints

- One transaction for the block replacement and the new version.
- Existing versions are never modified.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The confirmation box and the web (epic 02).
- Lifecycle (epic 03), the summary (epic 05).

## Definition of done

- Tests for the restore of code, of a deleted block, of the latest version, and the errors pass; the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
