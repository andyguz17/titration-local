# Ticket 03 · Publish a version

Feature: `analysis-versions` · Epic: `03-publish-and-deprecate-in-the-service` · Size: M · Depends on: `03-publish-and-deprecate-in-the-service/02-publish-checks`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` (S4; the feature folder's `brief.md` decisions 2 and 3)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md` (`PublishAnalysisVersion` is its named example)
- `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `0019-analysis-execution-engine.md` (scheduled runs only for published analyses)
- `services/titration/Titration.Application/Analyses/Versions/` (epic 01), `PreparePublish` (ticket 02)

## Requirement

Command `PublishAnalysisVersion`: `POST /analyses/{id}/publish`, `Idempotency-Key` required, body `{ "message": string }` (1 to 200 characters) → 201 `{ version, publishedAt, publishedBy }`.

1. Re-evaluates the four server checks; if any is not `passed`, 409 `checks_not_passed` with `{ code, message, checks: [failing ids] }` and no change.
2. Creates version `(x+1).0` as a copy of the latest saved version's snapshot (same blocks), with the message, `published` true, `publishedAt`, `publishedBy` the caller's name, compared against the previous version the way Save version compares (it will read as unchanged, `summary.status` `skipped`).
3. Sets the analysis `lifecycle` to `published`, `version` and `latestVersion` to the new number and `publishedVersion` to it. A previously published version keeps `published` true in History (it was published once); `publishedVersion` names the current one.
4. Logs `Analysis {AnalysisId} published as {Version}`.

Errors: 400 `message_required`, 404 `analysis_not_found`, 409 `checks_not_passed`, 409 `no_version_to_publish` (no saved version), 409 `analysis_deprecated`.

Scheduled runs: nothing changes here; they already fire only for `published` analyses and record the analysis's version, which is now the published number until the next save.

## Acceptance

1. Given `pending-by-weekday` with version 0.2 and an ok run of it, `POST /publish` with "First publication" answers 201 `version` "1.0"; `GET /analyses/{id}` has `lifecycle` "published", `version` "1.0", `latestVersion` "1.0", `publishedVersion` "1.0"; `GET /versions` lists 1.0 first with `published` true, `message` "First publication", `changes` all unchanged.
2. Given the latest version has no ok run, `POST /publish` answers 409 `checks_not_passed` naming `last-run-succeeded` and the lifecycle stays.
3. Given no saved version, 409 `no_version_to_publish`.
4. After publishing, saving a version gives 1.1 (`published` false) and `publishedVersion` stays "1.0"; after an ok run of 1.1, publishing again gives 2.0 and `publishedVersion` "2.0" while 1.0 still reads `published` true.
5. The same `Idempotency-Key` twice publishes once.

## Constraints

- One transaction for the version and the lifecycle change.
- Feature folder `Titration.Application/Analyses/Versions/PublishAnalysisVersion/`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deprecate (ticket 04), the page (epic 04).

## Definition of done

- Tests for the publish, the refusals, the renumbering across two publications and the idempotency pass; the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
