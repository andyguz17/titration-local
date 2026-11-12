# Request for /analyze: ci-minutes

Slug: `ci-minutes`. Branch `chore/ci-minutes` (a chore, not a feature). Owner decisions are already taken (2026-11-03); the briefing should only confirm the open edges listed at the end.

## Problem (measured on GitHub, 29 Oct to 3 Nov 2026)

- 479 runs, 2,071 jobs, 5,828 billable minutes in four working days (monthly allowance 3,000).
- 83 pushes to pull requests, 22.6 jobs each, median 61 minutes per green push (p90 86).
- Services 2,682 min (titration tests 15 min x 87 runs; ingest 8 min x 88), Images 1,438 (1,208 on pull requests), Web 988 (test job 6 min: rebuilds the .NET API for the OpenAPI SDK, builds ui, 199 vitest files), Packages 345, Release 157.
- Rounding to the minute: 1,246 min (21 %); the four `ci` summary jobs alone 394 min for 5 seconds of work each. Fixed overhead (checkout, setup, post steps): 569 min.
- Pushes to `main` after a merge repeat the pull request's CI: 846 min (15 %).
- Every push builds the five images; the Actions cache is 12.2 GB over the 10 GB limit, so layers are evicted.
- The titration job builds the two runtime images twice (workflow steps and `prepare_runtime_tests.py`).
- `main` has no branch protection (`protected: false`, no rulesets): the required checks of ADR 0023 were never enabled.

## Decisions (owner, 2026-11-03)

1. A pull request runs only the areas its files touch, each area as one job that installs once, then checks, builds and tests. No separate `check` jobs, no `ci` summary jobs.
2. Nothing runs on a push to `main`.
3. The release runs the whole CI first (`verify`), then builds images, bundles, publishes, deploys. A pre-release tag (with `-`) is the rehearsal: verified and published, never deployed.
4. Images are built on a pull request only when a Dockerfile, `.dockerignore`, the web Caddyfile, the `build-image` action or a shared workspace file (lockfile, root package.json, pnpm-workspace, turbo.json, .nvmrc) changed.
5. Required checks for `main` become the area job names; a job skipped by the filter counts as passing. Never a `paths:` filter at the workflow trigger (leaves a required check pending forever). The owner enables protection after the merge.
6. Self-hosted runner and fewer pushes per pull request: out of scope, decided later.

## Reference implementation

`.claude/workflow/requests/ci-minutes-reference.patch` is a diff that implemented all of this once (PR #91, closed without merging because it skipped this workflow). It passed actionlint 1.7.7 and `pnpm check`; its CI run started correctly (the `changes` job selected every area, as expected for a change to the workflow itself) and was cancelled. Reuse it as the specification of each ticket, not as something to apply blindly:

- `.github/workflows/ci.yml` (new; `pull_request` + `workflow_call` with input `images` + `workflow_dispatch`): `changes` job with `dorny/paths-filter@ceb8a2b8f2d89434be7ff52d3de7ec3738c5cc9d` (v4.0.3, needs `pull-requests: read`), jobs `web`, `titration`, `ingest`, `mcp-assistant`, `packages`, `compose`, `image (<name>)` matrix. Filters with a shared YAML anchor.
- `.github/workflows/web.yml`, `services.yml`, `packages.yml`, `images.yml` removed.
- `.github/workflows/release.yml`: first job `verify: uses: ./.github/workflows/ci.yml` with `images: false` and `permissions: contents: read, pull-requests: read`; `images`, `runtimes`, `bundle` get `needs: [verify]`.
- `services/ingest/Ingest.Tests/Host/python_runtime_test.py` parses the `compose` job's `env:` (keys at 6 spaces) and the release `bundle` `Package` step: point its three `"images.yml"` references to `"ci.yml"`; keep the job's indentation and variables.
- Docs: ADR 0023 amendment 2026-11-03 + status line + index line in `docs/decisions/README.md`; `AGENTS.md` `.github/` row; `RELEASING.md` step 1 (no runs on main; `gh workflow run ci.yml --ref main` to run by hand) and step 3 (verify first) + dated line; skills `pre-push` (two lines), `release` ("Stop on red"), `repo-hygiene` (two `images.yml` mentions); `infra/README.md` one mention.

## Open edges for the briefing

- Whether `mcp` keeps its `--logger trx` artifact (dropped in the reference because it shares a job with the assistant's vitest).
- Whether `workflow_dispatch` should default `images` to true (reference: yes).
- Whether to clear the Actions cache once after the merge (`gh cache delete --all`, regenerable) or let it shrink.
- Validation of `release.yml`'s `verify` call: only a rehearsal tag proves it; the ticket's validation.md must say so instead of claiming it.
