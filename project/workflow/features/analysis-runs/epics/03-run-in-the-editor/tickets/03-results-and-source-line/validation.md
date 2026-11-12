# Validation 03 · Results and the source line

Feature: `analysis-runs` · Epic: `03-run-in-the-editor` · Ticket: `03-results-and-source-line`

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
- Open http://localhost:5184/analyses/tests-pending-at-discharge/editor, click Run and wait until no row reads "Running" (up to 3 minutes).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Click row 2 | One table; below it a source line reading "Output pending · Run " followed by a weekday, month, day and time, a small run id starting `run_`, " · v1.2.0 · data as of " and a date and time |
| 2 | Row 2's meta line | "N rows · M s" with N above 1,000 and a thousands separator |
| 3 | Click row 4 | A square segmented control with two items labelled by the output titles, "Breakdown by service line" and "Weekly pending rate"; the first selected shows a table and the source line "Output by_provider · …"; clicking the second shows a table with one row per week and the source line "Output trend · …" |
| 4 | Click row 6 | A line chart with 13 or 14 points and a source line under it |
| 5 | Click row 9 | Four stat tiles, each with a value and a unit; a source line |
| 6 | Click row 3 | Stat tiles (at least four) with the names `pending_rate`, `discharges`, `tests`, `median_hours` among them |
| 7 | Click Add block, add a query block, select it | The result area reads "Not run yet" and "This block has no result. Run block to see one." |
| 8 | Open http://localhost:5184/analyses/tests-pending-at-discharge/document | The sections of blocks 2 to 9 show their outputs (table, tiles, tables, chart, table, tiles) with source lines; block 4 shows both outputs |
| 9 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |
| 10 | `grep -rnE "#[0-9a-fA-F]{6}" apps/web/src --exclude=theme.css` (theme.css holds the colour tokens) | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
