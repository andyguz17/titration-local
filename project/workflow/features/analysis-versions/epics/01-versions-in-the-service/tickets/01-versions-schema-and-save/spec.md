# Ticket 01 · Versions schema and Save version

Feature: `analysis-versions` · Epic: `01-versions-in-the-service` · Size: L · Depends on: none

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md`
- `AGENTS.md` (rules 1, 2, 3, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `0011-postgresql-for-service-persistence.md`, `0014-titration-service.md`, `0015-openapi-contract.md`
- `services/titration/README.md`
- `services/titration/Titration.Application/Transforms/SaveTransformVersion.cs` (the existing version handler to mirror)
- `services/titration/Titration.Application/Analyses/` (`GetAnalysis`, `AnalysisDto`, `IAnalysisReader`, `IAnalysisWriter`, `Runs/RunAnalysis` for the Idempotency-Key handling and `organization.UserName`)
- `services/titration/Titration.Domain/Analyses/Analysis.cs`, `Block.cs`
- `services/titration/Titration.Infrastructure/Database/Migrations/004_*.sql`, `005_northgate_sample.sql`, `008_analysis_runs.sql`
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs`
- `services/titration/Titration.Tests/Analyses/`

## Requirement

Use case `SaveAnalysisVersion`. An analysis has an ordered list of immutable versions numbered `x.y` as text ("0.1", "0.2", "1.0", "1.3"). Saving creates the next version: `x.(y+1)` where `x.y` is the latest version, or `0.1` when none exists. A version holds the message, who saved it (the caller's name from the Organization context, as runs record `triggeredBy`), when, a snapshot of every block (id, position, type, title, language, code, in the Document or not), whether it is published, the number it was restored from when it was (ticket 03), and the stored comparison with the previous version (below).

The request carries the code on screen: `blocks: [{ id, code }]`. Before the snapshot is taken, the sent code replaces the stored code of those blocks in `analysis_blocks` (the working copy becomes the saved version); blocks not sent keep their stored code. Unknown block ids answer 400. The analysis's `version` becomes the new number. Messages are 1 to 200 characters after trimming.

The comparison against the previous version is computed once, at save, and stored with the version. It is never recomputed on read. Per block of the union of both snapshots:

- `change`: `added` (only in the new version), `removed` (only in the previous), `changed` (in both, something differs), `unchanged`.
- `facts`: a list of short English facts, in this vocabulary and order: `Added · N lines`, `Removed · N lines`, `Code changed · +A −R lines` (code blocks), `Text changed · N paragraphs` (commentary blocks, paragraphs separated by a blank line; N is the number of paragraphs that differ), `Title changed from "X" to "Y"`, `Moved from P to Q` (positions), `Added to the Document`, `Taken out of the Document`. `factLine` is the facts joined with ` · `. An unchanged block has an empty list.
- `diff`: the line diff of the code as `[{ kind: "same" | "added" | "removed", text, lineNumber }]` (`lineNumber` is the line in the new version for `same` and `added`, absent for `removed`); for an added or removed block every line is `added` or `removed`; empty for unchanged blocks. Use a standard longest-common-subsequence line diff.
- `summary`: the summary sentence per block, null until epic 05 fills it. The version carries `summary: { status: "pending" | "ready" | "skipped", model, inputTokens, outputTokens, updatedAt }`; this ticket stores `status` as `pending` when any block changed and `skipped` when nothing changed. Epic 05 owns moving it.

The first version of an analysis compares against an empty previous version: every block is `added`.

Seeds: a new migration backfills every seeded analysis whose `lifecycle` is `published` with version `1.0`, published, message "Seeded sample", saved by "Northgate Health" at the analysis's `updated_at`, snapshot of its current blocks, every block `added`, `summary.status` `skipped`; sets `analyses.version` to `1.0` and `run_version` to `1.0` where it was `v1.2.0`; and updates the `source_version` of seeded block outputs from `v1.2.0` to `1.0`. Analyses without versions keep `version` null.

Contract (group `/analyses/{id}`, Organization scoped like every route):

- `POST /versions`, `Idempotency-Key` required the way `POST /runs` requires it; body `{ "message": string, "blocks": [{ "id": string, "code": string }] }` → 201 `{ number, message, savedBy, savedAt, published: false, restoredFrom: null, changes: { added, changed, removed, unchanged }, summary: { status } }`. Errors: 400 `message_required`, 400 `unknown_block`, 404 `analysis_not_found`, 409 `analysis_deprecated` (epic 03 adds the state; the code exists now).
- `GET /analyses/{id}` gains `latestVersion` (number or null) and `publishedVersion` (number or null); `version` stays and equals `latestVersion`.
- The OpenAPI document describes the new route and fields.

Log one structured line per saved version: `Analysis {AnalysisId} saved as version {Version} with {Changed} changed blocks` with ids only, never code or messages.

## Acceptance

1. Given `pending-by-weekday` has no versions, when `POST /versions` is sent with message "First save" and `blocks: []`, then 201 with `number` "0.1", `published` false, `changes.added` equal to the number of blocks and `summary.status` "pending"; `GET /analyses/pending-by-weekday` answers `version` "0.1" and `latestVersion` "0.1".
2. Given version 0.1, when a second save sends block `pending-by-weekday-b1` with its stored code plus the line `-- grouped by week`, then 201 with `number` "0.2", `changes.changed` 1 and `changes.unchanged` the rest; `GET /analyses/pending-by-weekday` shows block b1 with the new code.
3. When a save sends `message` "" or a block id that does not belong to the analysis, then 400 with `message_required` or `unknown_block` and no version is created.
4. When the same `Idempotency-Key` is sent twice, then the second answer repeats the first and only one version exists.
5. Given a fresh database, `tests-pending-at-discharge` has `version` "1.0", `latestVersion` "1.0", `publishedVersion` "1.0"; `pending-tests-riverside` the same; `pending-by-weekday` null.
6. `services/titration/openapi/titration.json` describes `POST /analyses/{id}/versions` and the two new fields of the analysis.

## Constraints

- Versions and their stored comparison are written once and never updated except for the `summary` fields (epic 05) and `published` (epic 03). No endpoint edits or deletes a version.
- Numbers are text `x.y`; order versions by `(x, y)` numerically, never as strings.
- Feature folders under `Titration.Application/Analyses/Versions/` with one command and handler per use case (`SaveAnalysisVersion`); readers and writers in `Titration.Infrastructure/Analyses/Versions/`; migrations numbered after the last existing one.
- Vocabulary: "Save version", "version", never "commit", "revision" or "snapshot" in the contract or copy.
- No PHI in logs; messages are not logged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Reading versions and the diff back (ticket 02), restore (ticket 03), runs recording the version (ticket 04).
- Lifecycle changes, publish, deprecate (epic 03).
- Calling the Assistant (epic 05).
- Any web change.

## Definition of done

- Tests for the numbering, the comparison (added, removed, changed code, changed text, title, move, in and out of the Document), the idempotency, the errors and the seed migration pass; the existing tests still pass (update the run tests that expected `v1.2.0`).
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
