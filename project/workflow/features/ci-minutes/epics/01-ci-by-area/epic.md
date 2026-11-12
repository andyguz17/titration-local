# Epic 01 · CI by area, nothing on main, verified releases

Feature: `ci-minutes` · Status: see `state.json`

## Goal

A push to a pull request starts one workflow, `CI`, whose `changes` job reads the files the pull request touched and starts only the areas they affect: `web`, `titration`, `ingest`, `mcp-assistant`, `packages`, `compose`, and the `image (<name>)` matrix only when an image recipe or a shared file changed. There are no `check` jobs, no `ci` summary jobs and no `.trx` uploads. A merge to `main` starts nothing. A `v*` tag starts `release.yml`, whose first job `verify` runs the whole `CI` without images; the image, runtime and bundle jobs wait for it. A tag with a hyphen is verified and published, never deployed.

## Why this is one testable unit

The person sees it on GitHub without reading code: the Actions tab of this chore's pull request shows a single `CI` run with named area jobs; after the merge, `main` shows no new run; the next rehearsal tag shows `verify` running first. Locally, actionlint and the Python test that parses the workflows pass.

## Start

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-minutes`. Go 1.26 and Python 3 with PyYAML are installed (CONTRIBUTING.md). No server is needed.

```sh
go run github.com/rhysd/actionlint/cmd/actionlint@v1.7.7 -color never .github/workflows/ci.yml .github/workflows/release.yml
python -I services/ingest/Ingest.Tests/Host/python_runtime_test.py .
```

Open: https://github.com/HeliosSoftware/titration/pull/<this chore's PR>/checks after `/execute` opens the pull request. Ready when: the Checks tab lists a run named `CI`.

## Scenarios

### S1 · One workflow, one job per area, on the pull request

- Given: the pull request of this chore is open and its latest push has finished.
- When: the person opens the Checks tab of the pull request.
- Then: exactly one workflow run is listed for the head commit, named `CI`. Its jobs are `changes`, `web`, `titration`, `ingest`, `mcp-assistant`, `packages`, `compose` and five `image (...)` jobs (`titration`, `ingest`, `web`, `assistant`, `mcp`); every one of them is green. No job is named `check` or `ci`. No run named `Web`, `Services`, `Packages` or `Images` exists for that commit. (All areas ran because `ci.yml` itself is in the shared filter.)

### S2 · A filtered pull request runs only its area

- Given: `main` has this chore merged.
- When: the person opens a pull request from `main` that changes only one file under `apps/web/` (for example a comment in a `.ts` file) and waits for its checks.
- Then: the `CI` run shows `changes` and `web` green and every other job as skipped; no image job ran. The pull request's checks are all green, skipped jobs included. The person closes the pull request without merging.

### S3 · Nothing runs on main

- Given: this chore has just been merged to `main`.
- When: the person runs `gh run list --branch main --limit 5 --json name,headSha,event` and compares with `git rev-parse origin/main`.
- Then: no run has the merge commit as `headSha`. The last run on `main`, if any, belongs to an older commit.

### S4 · A release verifies first and a pre-release never deploys

- Given: the person follows RELEASING step 2 and pushes a rehearsal tag `v0.0.0-rehearsal.<YYYYMMDDHHMM>` on `main`.
- When: the person opens the `release.yml` run of that tag.
- Then: the first job is `verify` and it contains the `CI` jobs (`changes` plus every area, no image job inside `verify`); `images (...)`, `images (runtimes)` and `bundle` start only after `verify` is green; the Release is created as a pre-release with fourteen assets; the `deploy` job is skipped. The person then deletes the pre-release and the tag (`gh release delete <tag> --cleanup-tag --yes`). This scenario is the runtime proof of ticket `02-release-verify`; it is expected to happen with the next release's rehearsal, not necessarily right after the merge.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ci-workflow` | M | none | `ci.yml` with `changes` + area jobs + image matrix replaces the four workflows; `python_runtime_test.py` reads `ci.yml` |
| `02-release-verify` | S | `01-ci-by-area/01-ci-workflow` | `release.yml` starts with `verify` (calls `ci.yml`, `images: false`); `images`, `runtimes`, `bundle` need it |
