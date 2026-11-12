# Epic 01 · Versions in the service

Feature: `analysis-versions` · Status: see `state.json`

## Goal

Titration keeps a history for every analysis. A request with a message and the code on screen creates version x.(y+1) (0.1 for the first), stores a snapshot of every block and the facts of what changed against the previous version, block by block, with the line diff. Versions can be listed and read, a version can be restored (a new version with its content), and every run records the version number that was current when it ran. The seeded published analyses start with version 1.0.

## Why this is one testable unit

Everything is observable through the HTTP API with curl: create versions, read them back with their diffs, restore, and see the version on a run. No page is needed.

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

`H` below means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday` (a seeded draft with no versions).

## Scenarios

### S1 · Save the first version

- Given: the seeded draft `pending-by-weekday` has no versions (`curl -s $H $A/versions` answers `{"versions":[],"latest":null,"publishedVersion":null}`)
- When: `curl -s -X POST $H -H "Idempotency-Key: s1" -d '{"message":"First save","blocks":[]}' $A/versions`
- Then: 201 with `"number":"0.1"`, `"message":"First save"`, a `savedBy` name and `savedAt`; `GET $A/versions` lists one version and `"latest":"0.1"`

### S2 · Save a change and read what changed

- Given: version 0.1 exists and block `pending-by-weekday-b1` is a query block
- When: a second save sends that block with its code plus one line `-- grouped by week` appended, message "Group by week"
- Then: 201 with `"number":"0.2"`; `GET $A/versions/0.2` has `changes.summary` with `changed` 1 and the other blocks `unchanged`; the changed block's `facts` reads `["Code changed · +1 −0 lines"]`, its `diff` holds the new line with `"kind":"added"`, and `summary.status` is `"pending"` or `"skipped"`

### S3 · Restore makes a new version

- Given: versions 0.1 and 0.2
- When: `curl -s -X POST $H -H "Idempotency-Key: s3" $A/versions/0.1/restore`
- Then: 201 with `"number":"0.3"`, `"message":"Restored from 0.1"`, `"restoredFrom":"0.1"`; `GET $A` shows block b1 with the code of 0.1 (no `-- grouped by week`); `GET $A/versions` lists 0.3, 0.2, 0.1 in that order

### S4 · Runs record the version

- Given: version 0.3 is the latest
- When: `curl -s -X POST $H -H "Idempotency-Key: s4" -d '{}' $A/runs`, then poll `GET $A/runs/{id}` until it finishes
- Then: the run has `"version":"0.3"`; `GET $A/versions/0.3` lists that run under `runs`

### S5 · Seeds start at 1.0

- Given: a fresh database
- When: `curl -s $H http://localhost:5162/analyses/tests-pending-at-discharge/versions`
- Then: one version `"number":"1.0"`, `"published":true`, and `"publishedVersion":"1.0"`; `GET /analyses/tests-pending-at-discharge` has `"version":"1.0"`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-versions-schema-and-save` | L | none | Tables, numbering, `SaveAnalysisVersion` from the code on screen, the structural diff stored with the version, seeds backfilled to 1.0 |
| `02-list-and-get-with-diff` | M | 01 | `ListAnalysisVersions` and `GetAnalysisVersion` with blocks, facts, line diff, summary status and runs |
| `03-restore-version` | M | 02 | `RestoreAnalysisVersion` creates a new version with the chosen content and replaces the stored blocks |
| `04-runs-record-the-version` | S | 01 | A run records the latest saved version number; the run detail and the version detail show it |
