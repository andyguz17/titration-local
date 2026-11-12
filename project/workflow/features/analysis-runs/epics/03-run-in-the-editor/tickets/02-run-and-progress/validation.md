# Validation 02 · Run and progress

Feature: `analysis-runs` · Epic: `03-run-in-the-editor` · Ticket: `02-run-and-progress`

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
- The analysis has never run (fresh database).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/tests-pending-at-discharge/editor | Every result-bearing row 2 to 9 reads "Not run yet" (row 8 is commentary and keeps its own line); Run is enabled; Run block in the detail of row 2 is enabled |
| 2 | Click Run | Run becomes disabled with the hint "A run is in progress"; within 5 seconds the first unfinished row reads "Running · N s" where N increases each second (row 2 is a 1 s query and may already read its data line such as "2,792 rows · 0.8 s", because the page re-reads the run once per second); rows already finished in this run show their data line, never "Not run yet"; later rows read "Queued" |
| 3 | Wait up to 3 minutes | Rows turn one after another to a data line ("N rows · M s" or a measures line); when the last finishes Run is enabled and not primary; no row reads "Running" |
| 4 | Open the browser network panel; click row 2, Show code, add a new last line `limit 2000` to the code (so the code changes), click Run block | A request `POST /api/titration/analyses/tests-pending-at-discharge/runs` whose body has `"blockId":"tests-pending-at-discharge-b2"` and a `blocks` entry whose `code` ends with `limit 2000`; only row 2 shows "Running · N s"; the other rows keep their data lines |
| 5 | While row 2 runs, look at the detail | The previous result is dimmed with a line "The result below is from the last run. It updates when this run finishes." |
| 6 | When row 2 finishes | The editor status no longer reads "Edited by you · not run yet"; the editor bar shows "Code is not saved yet · Save version arrives later"; row 2 reads "Unsaved changes" and a data line |
| 7 | Click Run; switch to another browser tab for 10 seconds; switch back | Within 2 seconds the rows show the current state (a later block running or all done) |
| 8 | Wait until the run finishes; stop the titration service (Ctrl+C); reload the page (accept the unsaved-changes dialog); then start the service again and press Retry | After the reload: the Shell notice about the unavailable service with Retry is shown, and there is no Run button and no Run block button (nothing is cached, so no rows either). After Retry with the service back: the rows and the selected block's result are visible again and Run is back |
| 9 | Start the service again (same command); `docker stop titration-hfs-validate`; wait 20 seconds; reload the page | Run is disabled with the hint "Data is not available" |
| 10 | `docker start titration-hfs-validate`; `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |
| 11 | `grep -n "polling" apps/web/README.md` | A line records the one-second re-read of an active run as a dated exception |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
