# Validation 03 · Query blocks

Feature: `analysis-runs` · Epic: `02-run-engine` · Ticket: `03-query-blocks`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
# HFS standalone: the exact `docker run` of services/titration/README.md, section "HFS", with --name titration-hfs-validate and host port 5171
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5171 pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and `runs.workerLastTickAt`.

## Preconditions

- Docker Desktop is running; ports 5486, 5171, 5162 free.
- `PSQL` means `docker exec titration-pg-validate psql -U postgres -d titration -c`.
- `P` means the parameters JSON `{"periodStart":"2026-07-01","periodEnd":"2026-10-01","serviceLine":"all"}` (quote it for your shell).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PSQL "insert into analysis_runs (organization_id,id,analysis_id,kind,status,trigger,triggered_by,queued_at,parameters) values ('northgate-health','run_q1','tests-pending-at-discharge','analysis','queued','person','Validator',now(),'P'); insert into analysis_run_blocks (organization_id,run_id,block_id,position,title,type,code,status) select 'northgate-health','run_q1',id,position,title,type,code,'queued' from analysis_blocks where analysis_id='tests-pending-at-discharge' and id='tests-pending-at-discharge-b2'"` | Both inserts succeed |
| 2 | Wait up to 60 seconds, polling `PSQL "select status, reason from analysis_runs where id='run_q1'"` every 5 seconds | Reaches `ok` with empty reason |
| 3 | `PSQL "select status, row_count, elapsed_ms > 0 from analysis_run_blocks where run_id='run_q1'"` | `ok`, a number between 2500 and 5000, `t` |
| 4 | `PSQL "select name, kind, title, jsonb_array_length(payload->'columns') as cols, payload->>'totalRows' as total from analysis_run_outputs where run_id='run_q1'"` | `pending`, `table`, `Pending tests in the period` (the block's title as seeded), `9`, the same number as step 3 |
| 5 | `PSQL "select payload->'columns'->0->>'meaning' from analysis_run_outputs where run_id='run_q1'"` | `Pseudonymous encounter id` |
| 6 | Repeat step 1 with id `run_q2` and `'{"periodStart":"2026-07-01","periodEnd":"2026-10-01","serviceLine":"Hospital Medicine"}'` as parameters; wait as in step 2; `PSQL "select row_count from analysis_run_blocks where run_id='run_q2'"` | `ok`; a number above 0 and smaller than step 3's |
| 7 | `PSQL "insert into analysis_runs (organization_id,id,analysis_id,kind,status,trigger,triggered_by,queued_at,parameters) values ('northgate-health','run_q3','tests-pending-at-discharge','analysis','queued','person','Validator',now(),'P'); insert into analysis_run_blocks (organization_id,run_id,block_id,position,title,type,code,status) values ('northgate-health','run_q3','tests-pending-at-discharge-b2',2,'Pending','query','select collected_ts from v_pending_at_discharge','queued'),('northgate-health','run_q3','tests-pending-at-discharge-b3',3,'Summary','commentary','x','queued')"`; wait as in step 2 | Run `failed`; `PSQL "select position,status,reason from analysis_run_blocks where run_id='run_q3' order by position"` gives 2 `failed` with a reason starting `Failed:` containing `collected_ts`, and 3 `not_run` with `Not run · stopped after block 2 failed` |
| 8 | Same as step 7 with id `run_q4` and the code `select * from nothing_here` | Block 2 reason `View nothing_here is not available` |
| 9 | `docker stop titration-hfs-validate`; same as step 7 with id `run_q5` and the seeded code (use the `select … from analysis_blocks` form of step 1) | Block 2 reason `Data is not available`; run `failed` |
| 10 | `docker start titration-hfs-validate`; read the service console output | Block lines carry the block id, `rowCount` and `elapsed`; no line contains `select` |
| 11 | `pnpm --filter @titration/titration check` and `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
