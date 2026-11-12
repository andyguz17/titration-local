# Epic 03 · Publish and deprecate in the service

Feature: `analysis-versions` · Status: see `state.json`

## Goal

An analysis has three states, Draft, Published and Deprecated. The service answers the publish checks with each one's state and reason and lists what goes out since the last published version. Publish creates the next whole version (1.0, 2.0) from the latest saved version and marks the analysis Published. Deprecate marks it Deprecated: every write answers 409, scheduled runs no longer fire for it.

## Why this is one testable unit

Everything is observable with curl: the checks, the publish, the deprecation and the refusals that follow.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-versions -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-versions -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
```

Open: `http://localhost:5162`. Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`.

`H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`.

## Scenarios

### S1 · Three states only

- Given: a fresh database
- When: `curl -s $H "http://localhost:5162/analyses?folder=pending-at-discharge"`
- Then: every `lifecycle` is `draft`, `published` or `deprecated`; `send-out-results-after-discharge` (seeded as validated) reads `draft`; the OpenAPI document `services/titration/openapi/titration.json` lists exactly those three values

### S2 · Checks block before a run

- Given: `pending-by-weekday` with one saved version and no run of it
- When: `curl -s $H $A/publish-checks`
- Then: `canPublish` is false, `nextVersion` is `"1.0"`, the check `last-run-succeeded` is `waiting` with reason "Run the analysis first", `outputs-exist` is `waiting`, `clinical-drafts-reviewed` and `views-available` are `passed`

### S3 · Checks pass after a run, publish

- Given: a run of the latest version finished `ok` (`POST $A/runs` with `{}` and polled)
- When: `curl -s $H $A/publish-checks` then `curl -s -X POST $H -H "Idempotency-Key: p1" -d '{"message":"First publication"}' $A/publish`
- Then: every check is `passed` and `canPublish` is true; publish answers 201 with `"version":"1.0"`; `GET $A` has `"lifecycle":"published"`, `"version":"1.0"`, `"publishedVersion":"1.0"`; `GET $A/versions` lists 1.0 first with `"published":true`

### S4 · Publish refused when a check fails

- Given: a saved version whose last run failed (a save with a block whose SQL is `select nope from v_pending_at_discharge`, then a run)
- When: `POST $A/publish`
- Then: 409 `{"code":"checks_not_passed", ...}` naming `last-run-succeeded`; the lifecycle does not change

### S5 · Deprecate

- Given: a published analysis
- When: `curl -s -X POST $H -H "Idempotency-Key: d1" $A/deprecate`
- Then: 200 with `"lifecycle":"deprecated"`, `deprecatedAt` and `deprecatedBy`; then `POST $A/versions`, `POST $A/runs`, `PUT $A/parameters` and `POST $A/publish` all answer 409 `analysis_deprecated`; `GET $A` and `GET $A/versions` still answer 200

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-lifecycle-three-states` | S | epic 01 ticket 01 | Draft, Published, Deprecated in the domain, the database and the contract; seeds mapped |
| `02-publish-checks` | M | epic 01 tickets 02 and 04, 01 | `PreparePublish`: the four server checks with state and reason, `nextVersion`, what goes out since the last published version |
| `03-publish-version` | M | 02 | `PublishAnalysisVersion`: the next whole version from the latest saved version, marked published; refusals |
| `04-deprecate-analysis` | M | 03 | `DeprecateAnalysis`; writes refused with 409; scheduled runs stop |
