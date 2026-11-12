# Validation 02 · Schema and the Northgate seed

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Ticket: `02-schema-and-seed`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`. PowerShell: `$env:ConnectionStrings__titration = "Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration"` before the dev command.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5484:5432 -d postgres:17
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"database":"available"`.

## Preconditions

- Docker Desktop is running; ports 5484 and 5162 free.
- `PSQL` below stands for `docker exec titration-pg-validate psql -U postgres -d titration -tAc`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PSQL "select name from schema_migrations order by name"` | Two lines: `0001_analyses.sql`, `0002_northgate_sample.sql` |
| 2 | `PSQL "select count(*) from analysis_folders"` | 5 |
| 3 | `PSQL "select count(*) from analyses"` | 11 |
| 4 | `PSQL "select count(*) from analyses where folder_id is null"` | 2 |
| 5 | `PSQL "select title, lifecycle, version, owner from analyses where title='Tests Pending at Discharge'"` | One row: `published`, `v1.2.0`, `Maya Okafor` |
| 6 | `PSQL "select count(*) from analysis_blocks b join analyses a on a.id=b.analysis_id where a.title='Tests Pending at Discharge'"` | 9 |
| 7 | `PSQL "select position, type, in_document, draft_state from analysis_blocks b join analyses a on a.id=b.analysis_id where a.title='Tests Pending at Discharge' and position in (1,2) order by position"` | `1|commentary|t|needs-review` and `2|query|f|` |
| 8 | `PSQL "select count(*) from analysis_block_outputs o join analysis_blocks b on b.id=o.block_id join analyses a on a.id=b.analysis_id where a.title='Tests Pending at Discharge'"` | 7 |
| 9 | `PSQL "select count(*) from analysis_views"` and `PSQL "select count(*) from analysis_view_sample_rows"` | 7 and 35 |
| 10 | `PSQL "select count(*) from analysis_view_columns c join analysis_views v on v.id=c.view_id where v.name='v_pending_at_discharge'"` | 9 |
| 11 | Stop the service (Ctrl+C) and start it again with the same command; wait for health `available`; repeat step 1 | Still exactly two lines |
| 12 | `grep -il "password=" services/titration/migrations/*.sql` | No file listed |
| 13 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
