# Validation 01 · Parameters in place

Feature: `analysis-runs` · Epic: `03-run-in-the-editor` · Ticket: `01-parameters-in-place`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
# HFS standalone: the exact `docker run` of services/titration/README.md, section "HFS", with --name titration-hfs-validate and host port 5171
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5171 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5486, 5171, 5162, 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/tests-pending-at-discharge`.
- Create one finished run first: `curl -s -X POST $H -H "Idempotency-Key: v301" -d '{}' $A/runs`, then poll `GET $H $A/runs/<id>` every 10 seconds until `"status":"ok"` (up to 3 minutes).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/tests-pending-at-discharge/editor | The views line reads "Period Jul 1 – Sep 30, 2026" and "Service line All"; no row reads "Parameters changed"; Run is enabled and not primary |
| 2 | Click the period value, set Aug 1, 2026 to Sep 30, 2026, leave the field (Tab or click elsewhere) | The views line reads "Period Aug 1 – Sep 30, 2026"; the result-bearing rows 2 to 7 and 9 read "Parameters changed"; row 1 and row 8 (commentary) do not; Run is primary |
| 3 | Reload the page | Same as step 2 |
| 4 | Click row 2 | Above the result a line reads "Parameters changed. Run to see results for the new parameters."; the result is still shown |
| 5 | Click the period value, set the end date to Jul 15, 2026 with the start Aug 1, 2026, leave the field | A message "The period must end after it starts." under the chip; the views line still reads Aug 1 – Sep 30, 2026 |
| 6 | `curl -s $H $A` | `periodStart` `2026-08-01`, `periodEnd` `2026-09-30`; every block with a `result` has `"parametersChanged":true` |
| 7 | `curl -s -X PUT $H -d '{"periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"all"}' $A/parameters` | 200; the blocks have `"parametersChanged":false` |
| 8 | `curl -s -w "\n%{http_code}" -X PUT $H -d '{"periodStart":"2026-09-30","periodEnd":"2026-07-01","serviceLine":"all"}' $A/parameters` | `"code":"invalid_parameters"`; `422` |
| 9 | Reload the page | No row reads "Parameters changed"; Run is not primary |
| 10 | `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | All exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
