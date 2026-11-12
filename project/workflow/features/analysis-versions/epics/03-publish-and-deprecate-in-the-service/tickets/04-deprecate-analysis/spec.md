# Ticket 04 · Deprecate an analysis

Feature: `analysis-versions` · Epic: `03-publish-and-deprecate-in-the-service` · Size: M · Depends on: `03-publish-and-deprecate-in-the-service/03-publish-version`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` (S5; the feature folder's `brief.md` decisions 7 and 11)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Analyses/AnalysisGuard.cs` (where write rules live today), every write handler under `Analyses/` and `Analyses/Runs/`, `Analyses/Versions/`
- `services/titration/Titration.Infrastructure/Analyses/Runs/NpgsqlScheduledRunScan.cs`

## Requirement

Command `DeprecateAnalysis`: `POST /analyses/{id}/deprecate`, `Idempotency-Key` required, empty body → 200 `{ lifecycle: "deprecated", deprecatedAt, deprecatedBy }`. Only a `published` analysis can be deprecated: a draft answers 409 `analysis_not_published`; an already deprecated one answers 200 with the stored values (idempotent by state).

After deprecation the analysis is read-only. Every write on it answers 409 `analysis_deprecated` with the message "This analysis is deprecated.": add, delete, move blocks, set a block in or out of the Document, approve or request changes on a clinical draft, set parameters, run the analysis or a block, re-run, save a version, restore, publish, deprecate again is the exception above. Moving the analysis between folders stays allowed. Reads (`GET /analyses/{id}`, versions, runs, outputs, CSV) keep answering 200. The scheduled run scan skips it (it already selects `published` only; add a test that proves a deprecated analysis is skipped). The library list and Home show `deprecated`.

Log `Analysis {AnalysisId} deprecated by {UserId}`.

## Acceptance

1. Given a published `pending-by-weekday`, `POST /deprecate` answers 200 with `lifecycle` "deprecated", `deprecatedAt` now and `deprecatedBy` the caller's name; `GET /analyses/{id}` shows the three fields.
2. Afterwards `POST /versions`, `POST /runs`, `POST /blocks`, `PUT /parameters`, `POST /versions/{n}/restore` and `POST /publish` answer 409 `analysis_deprecated`; `GET /analyses/{id}`, `GET /versions`, `GET /runs` answer 200.
3. A draft analysis answers 409 `analysis_not_published`.
4. The library list shows `lifecycle` "deprecated" for it; a schedule for it does not fire (test).

## Constraints

- One rule in one place (the guard) applied to every write; no per-handler copy of the check.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Re-enabling a deprecated analysis (pending row).
- The web (epic 04).

## Definition of done

- Tests for the deprecation, every refused write, the allowed reads, the draft refusal and the schedule skip pass; the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
