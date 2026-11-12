# Epic 04 · Runs segment

Feature: `analysis-runs` · Status: see `state.json`

## Goal

The analysis has a Runs segment next to Editor and Document: every run named by when it ran, with its trigger and outcome, filtered All / Failed / Previews; the selected run shows its facts (triggered by, started and duration, version, data as of, parameters), its outputs behind a segmented control, Re-run and Download CSV; the schedule line at the foot says when the schedule fires next.

## Why this is one testable unit

A person opens Runs, reads the list next to `Runs.dc.html`, selects runs, downloads a CSV and opens it, presses Re-run and sees a new run appear first with the same parameters, all through the page.

## Start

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

Open: http://localhost:5184/analyses/tests-pending-at-discharge/runs at 1440 × 900 next to `docs/design/mockups/analysis/Runs.dc.html`. Ready when: the Editor page shows the blocks; run the analysis twice from the Editor (one ok, one with block 2 broken) before the scenarios.

## Scenarios

### S1 · The list

- Given: two runs, one ok and one failed
- When: the person opens Runs
- Then: the views line segmented reads Editor | Document | Runs 2; the list shows the failed run first (newest), each row with the trigger above ("Maya Okafor" or whoever ran it, or "Schedule"), the name "<Weekday Mon DD · HH:MM>", the second line "v1.2.0 · Jul 1 – Sep 30 · All", the outcome at the right ("ok" or "failed" as status text) and the failed run's reason in red; the filters read All 2 · Failed 1 · Previews 0; the foot reads "Runs every Monday at 06:00, America/Chicago" with Change disabled ("Arrives with schedules")

### S2 · The detail

- Given: S1
- When: the person selects the ok run
- Then: the head reads "Run · person · ok" and the name; the facts list: Triggered by <name>, Started <date time · N s>, Version v1.2.0, Data as of <date time>, Parameters "Jul 1 – Sep 30, 2026 · All"; the outputs behind a segmented control named by output (pending, summary, by_provider, trend, tail, …); Compare and Pin to a report disabled with hints; Re-run enabled; Download CSV on each table or measures output

### S3 · Download

- Given: S2, output `pending` shown
- When: the person presses Download CSV
- Then: a file `tests-pending-at-discharge_<run id>_pending.csv` downloads whose first line is the nine column names and which has as many data lines as the output's rows

### S4 · Re-run

- Given: the analysis's period changed since the ok run (Aug 1 – Sep 30)
- When: the person presses Re-run on the ok run
- Then: a new run appears first in the list as running, trigger the person, and its second line still reads "Jul 1 – Sep 30" (the original parameters); when it finishes it is ok and its detail shows "Re-run of <original run name>"

### S5 · No runs

- Given: an analysis never run (Pending by Weekday)
- When: the person opens its Runs
- Then: "No runs yet." with a Run button that starts a run and returns to the Editor

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-runs-list-and-detail-api` | M | epic 02 | `ListRuns` with filters and the schedule line, `GetRun` already exists; `DownloadOutput` as CSV; `ReRun` |
| `02-runs-segment-pages` | M | 01, epic 03 | The Runs route, list, filters, detail with the facts list and outputs, schedule line, empty state |
| `03-re-run-and-download` | M | 02 | Re-run and Download CSV wired in the page; the running row in the list |
