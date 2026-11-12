# Epic 02 · Ingest green

Feature: `ci-cleanup` · Status: see `state.json`

## Goal

The Services run shows `ingest` green. The four tests that failed on the first real CI run (run 40903101487 on `main`) pass because their prerequisites are part of the repo: ingest declares that it needs titration's build (which generates the internal contract document the tests read), the test project builds the identity harness it launches, and the HFS launcher test no longer needs a Docker image that exists only on one developer's machine. Someone who clones the repo fresh and runs the ingest tests gets the same result CI gets.

## Why this is one testable unit

The entry point is the `ingest` job of the Services run on the pull request: green or red. Locally, the entry point is the ingest test command on a tree where the generated files were deleted first.

## Start

From `/home/andres/Helios/titration/.claude/worktrees/ci-cleanup`:

```sh
pnpm install --frozen-lockfile
```

Open: the Services run of the latest push on the draft pull request. Ready when: the run has finished.

## Scenarios

### S1 · Ingest is green in CI

- Given: the latest push of the pull request
- When: you open the Services run
- Then: `check`, `titration`, `ingest`, `mcp`, `assistant` and `ci` are all green

### S2 · A clean tree builds what the tests need

- Given: `services/titration/openapi/` and `services/ingest/Ingest.IdentityHarness/bin/` deleted locally
- When: you run `pnpm turbo run build --filter=@titration/ingest` and then `dotnet build services/ingest/Ingest.Tests`
- Then: `services/titration/openapi/titration_internal.json` exists again and the harness `Ingest.IdentityHarness.dll` exists under `services/ingest/Ingest.IdentityHarness/bin/`

### S3 · The launcher test needs no Docker

- Given: Docker Desktop stopped
- When: you run the HFS launcher test script directly with Python
- Then: it prints `OK` and exits 0; the test file contains no call to the `docker` command

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-declared-build-dependencies` | M | `01-ci-by-area/02-services-workflow` | ingest depends on titration's build; Ingest.Tests builds the identity harness |
| `02-docker-free-launcher-test` | M | `02-ingest-green/01-declared-build-dependencies` | Council verdict: Docker-free launcher test, guard check, renamed Fact, dated lines |
