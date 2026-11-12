# Validation 04 · Deprecate an analysis

Feature: `analysis-versions` · Epic: `03-publish-and-deprecate-in-the-service` · Ticket: `04-deprecate-analysis`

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
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`; `T` means `http://localhost:5162/analyses/tests-pending-at-discharge` (seeded published).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -i -X POST $H -H "Idempotency-Key: d0" $A/deprecate` (a draft) | 409 `"code":"analysis_not_published"` |
| 2 | `curl -s -i -X POST $H -H "Idempotency-Key: d1" $T/deprecate` | 200 with `"lifecycle":"deprecated"`, a `deprecatedAt` timestamp and a `deprecatedBy` name |
| 3 | `curl -s $H $T \| jq '{lifecycle, deprecatedAt, deprecatedBy}'` | `deprecated`, a timestamp, a name |
| 4 | `curl -s -o /dev/null -w "%{http_code}\n" -X POST $H -H "Idempotency-Key: d2" -d '{"message":"x","blocks":[]}' $T/versions` | `409`, and the body of the same call without `-o` has `"code":"analysis_deprecated"` |
| 5 | `curl -s -o /dev/null -w "%{http_code}\n" -X POST $H -H "Idempotency-Key: d3" -d '{}' $T/runs`; `curl -s -o /dev/null -w "%{http_code}\n" -X PUT $H -d '{"periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"all"}' $T/parameters`; `curl -s -o /dev/null -w "%{http_code}\n" -X POST $H -H "Idempotency-Key: d4" $T/versions/1.0/restore`; `curl -s -o /dev/null -w "%{http_code}\n" -X POST $H -H "Idempotency-Key: d5" -d '{"message":"x"}' $T/publish` | `409` four times |
| 6 | `curl -s -o /dev/null -w "%{http_code}\n" $H $T`; `... $T/versions`; `... $T/versions/1.0`; `... $T/runs` | `200` four times |
| 7 | `curl -s -i -X POST $H -H "Idempotency-Key: d6" $T/deprecate` | 200 with the same `deprecatedAt` as step 2 |
| 8 | `curl -s $H "http://localhost:5162/analyses?folder=pending-at-discharge" \| grep -o '"id":"tests-pending-at-discharge"[^}]*' \| grep -o '"lifecycle":"[a-z]*"'` | `"lifecycle":"deprecated"` |
| 9 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
