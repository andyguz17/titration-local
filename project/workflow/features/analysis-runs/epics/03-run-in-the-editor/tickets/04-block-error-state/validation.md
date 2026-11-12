# Validation 04 · The block error state

Feature: `analysis-runs` · Epic: `03-run-in-the-editor` · Ticket: `04-block-error-state`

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
- Open http://localhost:5184/analyses/tests-pending-at-discharge/editor, click Run, wait until no row reads "Running" (up to 3 minutes).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Click row 2, Show code, replace the whole code with `select collected_ts from v_pending_at_discharge`, click Run | Row 2 runs; when it finishes, row 2 is styled as an error and its meta line starts "Failed:" and contains `collected_ts`; rows 3 to 9 keep the data lines they had before |
| 2 | Look at the detail of row 2 | An error block with the same reason and a "Show details" toggle; the previous table is still shown below, dimmed, with "The result below is from the last run."; no button named Quick fix or Fix with assistant anywhere in the detail |
| 3 | Click Show details | A monospace block appears with a longer message that contains `collected_ts`; the toggle now reads "Hide details" |
| 4 | Reload the page; click row 2 | Row 2 still shows the error and the detail still offers Show details |
| 5 | Show code, replace the code with `select * from v_pending_at_discharge where discharge_ts >= :period_start and discharge_ts < :period_end and (:service_line = 'all' or service_line = :service_line)`, click Run block; wait until it finishes | Row 2 is no longer styled as an error; its meta line is a data line; the detail shows a table and no error block |
| 6 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/tests-pending-at-discharge` | The block `tests-pending-at-discharge-b2` has `"lastFailure":null` |
| 7 | `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | All exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
