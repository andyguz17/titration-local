# Validation 02 · Publish checks and what goes out

Feature: `analysis-versions` · Epic: `03-publish-and-deprecate-in-the-service` · Ticket: `02-publish-checks`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-versions`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`.

## Preconditions

- Docker Desktop with Linux containers; ports 5487, 5172 and 5162 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`; `C` means `curl -s $H $A/publish-checks`.
- "Poll until finished" means `GET $A/runs/{id}` every 2 seconds until `status` is `ok` or `failed`, at most 120 seconds.
- Save 0.1: `curl -s -X POST $H -H "Idempotency-Key: c1" -d '{"message":"First save","blocks":[]}' $A/versions`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `$C` | `"canPublish":false`, `"nextVersion":"1.0"`, `"latestVersion":"0.1"`, `"publishedVersion":null`; checks in order `last-run-succeeded` (`waiting`, reason "Run the analysis first", `open` "runs"), `outputs-exist` (`waiting`), `clinical-drafts-reviewed` (`passed`), `views-available` (`passed`); `goesOut.since` null; every `goesOut.blocks` entry has `"change":"added"` |
| 2 | `curl -s -X POST $H -H "Idempotency-Key: c2" -d '{}' $A/runs`, poll until finished (`ok`), then `$C` | Every check `"state":"passed"`; `"canPublish":true`; `outputs-exist.reason` ends with "outputs" |
| 3 | `curl -s -X POST $H -H "Idempotency-Key: c3" -d '{"message":"Second save","blocks":[]}' $A/versions`, then `$C` | `last-run-succeeded` is `waiting` with "Run the analysis first" (the latest version 0.2 has no run); `"canPublish":false` |
| 4 | `curl -s -X POST $H -H "Idempotency-Key: c4" -d '{"message":"Broken","blocks":[{"id":"pending-by-weekday-b1","code":"select nope from v_pending_at_discharge"}]}' $A/versions`, then `curl -s -X POST $H -H "Idempotency-Key: c5" -d '{}' $A/runs`, poll until finished (`failed`), then `$C` | `last-run-succeeded` is `"failed"`, its `reason` starts "Failed:", `open` "runs"; `"canPublish":false` |
| 5 | `curl -s $H http://localhost:5162/analyses/tests-pending-at-discharge/publish-checks` | `"nextVersion":"2.0"`, `"publishedVersion":"1.0"`, `goesOut.since` "1.0", `goesOut.blocks` `[]` |
| 6 | `curl -s -i $H http://localhost:5162/analyses/nope/publish-checks` | 404 `"code":"analysis_not_found"` |
| 7 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
