# Ticket 02 · Publish checks and what goes out

Feature: `analysis-versions` · Epic: `03-publish-and-deprecate-in-the-service` · Size: M · Depends on: `01-versions-in-the-service/02-list-and-get-with-diff`, `01-versions-in-the-service/04-runs-record-the-version`, `03-publish-and-deprecate-in-the-service/01-lifecycle-three-states`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` ("Scope": Publish page; "Contracts and data": the checks list; the feature folder's `brief.md` decision 5)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/design/mockups/analysis/Publish.dc.html` (the checks column; "Tests pass", "Parameters have defaults" and value sets are not built)
- `services/titration/Titration.Application/Analyses/Runs/ListRuns.cs`, `GetRun.cs`, `ListViews.cs`, `GetAnalysis.cs` (clinical draft fields), `Versions/` (epic 01)

## Requirement

Query `PreparePublish`: `GET /analyses/{id}/publish-checks` → `{ canPublish, nextVersion, latestVersion, publishedVersion, checks: [...], goesOut: { since, blocks: [...] } }`.

Checks, in this order, each `{ id, label, state: "passed" | "waiting" | "failed", reason, open: "editor" | "runs" | null }`:

1. `last-run-succeeded`, label "Last run succeeded". The last run of kind `analysis` whose `version` equals `latestVersion`: `ok` → passed, reason "Run of {latestVersion} finished {finishedAt}"; `failed` → failed, reason "Failed: {run reason}", open `runs`; none (or no version) → waiting, reason "Run the analysis first" (or "Save a version first" when no version), open `runs`.
2. `outputs-exist`, label "Outputs exist in the last run". With that run `ok`: every block in the Document whose type produces output (query, compute, chart, measure) has at least one output in the run → passed, reason "{N} outputs"; otherwise failed, reason "Missing: {block titles}", open `editor`. Without an ok run → waiting, reason "Waiting for the last run".
3. `clinical-drafts-reviewed`, label "Clinical drafts reviewed". No block with a pending clinical draft → passed, reason "No drafts waiting" (or "{N} reviewed"); otherwise waiting, reason "{N} clinical draft(s) waiting", open `editor`.
4. `views-available`, label "Views available". Every view the analysis uses (its `analysis_views` rows) exists in HFS (`ListViews`) → passed, reason "{N} views"; otherwise failed, reason "Missing: {view names}", open `editor`. HFS unreachable → failed, reason "HFS did not answer".

`canPublish` is true when every check is `passed`. The web adds the fifth check, "Working copy saved", from its own state (ticket 04-01); the service cannot know the browser's draft.

`nextVersion` is `(x+1).0` where `x` is the first number of `latestVersion` ("1.0" when no version). `goesOut.since` is `publishedVersion` or null; `goesOut.blocks` compares the latest version's snapshot with the published version's snapshot (or with an empty snapshot for the first publication) using the same comparison as Save version, computed on request (it is not stored: it depends on which version is published), without `diff`, with `change`, `facts`, `factLine` and `summary` (the stored sentence of the latest version when the block changed in it, else null). Unchanged blocks are omitted.

Errors: 404 `analysis_not_found`; a deprecated analysis answers 200 with `canPublish` false and the checks as they are (epic 04 hides the page).

## Acceptance

1. Given `pending-by-weekday` with one saved version and no run of it, the checks read: `last-run-succeeded` waiting "Run the analysis first", `outputs-exist` waiting, `clinical-drafts-reviewed` passed, `views-available` passed; `canPublish` false; `nextVersion` "1.0"; `goesOut.since` null and `goesOut.blocks` lists every block as `added`.
2. Given a run of the latest version finished `ok`, every check is `passed` and `canPublish` true.
3. Given a saved version whose last run `failed`, `last-run-succeeded` is `failed` with a reason starting "Failed:" and `open` "runs".
4. Given a version saved after an `ok` run (so the latest version has no run), `last-run-succeeded` is waiting again.
5. Given `tests-pending-at-discharge` (published 1.0), `nextVersion` is "2.0", `goesOut.since` "1.0" and `goesOut.blocks` is empty while the latest version is 1.0.
6. Given a block with a pending clinical draft (seed or created through the existing endpoints), `clinical-drafts-reviewed` is waiting with "1 clinical draft waiting".

## Constraints

- Read-only; the four server checks only; no fake or placeholder checks.
- Reasons are plain English sentences without ids; dates in the Organization's zone the way runs are presented.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Publishing (ticket 03), the page (epic 04).

## Definition of done

- Tests for every check in every state, for `nextVersion`, for `goesOut` on a first and a later publication pass; the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
