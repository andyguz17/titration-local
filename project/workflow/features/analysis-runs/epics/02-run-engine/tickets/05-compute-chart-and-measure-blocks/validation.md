# Validation 05 · Compute, chart and measure blocks

Feature: `analysis-runs` · Epic: `02-run-engine` · Ticket: `05-compute-chart-and-measure-blocks`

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
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and `runs.workerLastTickAt`.

## Preconditions

- Docker Desktop with Linux containers and cgroup v2; ports 5486, 5171, 5162 free.
- `PSQL` means `docker exec titration-pg-validate psql -U postgres -d titration -c`.
- `P` means `{"periodStart":"2026-07-01","periodEnd":"2026-10-01","serviceLine":"all"}`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PSQL "insert into analysis_runs (organization_id,id,analysis_id,kind,status,trigger,triggered_by,queued_at,parameters) values ('northgate-health','run_c1','tests-pending-at-discharge','analysis','queued','person','Validator',now(),'P'); insert into analysis_run_blocks (organization_id,run_id,block_id,position,title,type,code,status) select 'northgate-health','run_c1',id,position,title,type,code,'queued' from analysis_blocks where analysis_id='tests-pending-at-discharge'"` | Inserts succeed (9 run blocks) |
| 2 | Poll `PSQL "select status, reason from analysis_runs where id='run_c1'"` every 10 seconds for up to 3 minutes | Reaches `ok` with empty reason |
| 3 | `PSQL "select position, status from analysis_run_blocks where run_id='run_c1' order by position"` | Nine rows, all `ok` |
| 4 | `PSQL "select block_id, name, kind from analysis_run_outputs where run_id='run_c1' order by block_id, position"` | Includes: `…-b2 pending table`, `…-b3 summary measures`, `…-b4 by_provider table`, `…-b4 trend table`, `…-b5 tail table`, `…-b6 <any name> chart`, `…-b7 top_tests table`, `…-b9 <names> measures` |
| 5 | `PSQL "select payload from analysis_run_outputs where run_id='run_c1' and name='summary'"` | A JSON array whose `name` values include `pending_rate`, `discharges`, `tests`, `median_hours`; every entry has a numeric `value` |
| 6 | `PSQL "select jsonb_array_length(payload->'rows') from analysis_run_outputs where run_id='run_c1' and name='top_tests'"` | `20` |
| 7 | `PSQL "select payload->'spec'->>'kind', jsonb_array_length(payload->'datasets'->'trend') from analysis_run_outputs where run_id='run_c1' and kind='chart'"` | `line` and a number between 13 and 14 |
| 8 | `PSQL "select count(*) from analysis_run_outputs where run_id='run_c1' and block_id='tests-pending-at-discharge-b9' and kind='measures'"` | At least `1`, and `PSQL "select payload from analysis_run_outputs where run_id='run_c1' and block_id='tests-pending-at-discharge-b9'"` shows entries each with a non-empty `unit` |
| 9 | `PSQL "insert into analysis_runs (organization_id,id,analysis_id,kind,status,trigger,triggered_by,queued_at,parameters) values ('northgate-health','run_c2','tests-pending-at-discharge','analysis','queued','person','Validator',now(),'P'); insert into analysis_run_blocks (organization_id,run_id,block_id,position,title,type,code,status) values ('northgate-health','run_c2','x1',1,'Dup','compute','output(\"a\", 1)\noutput(\"a\", 2)','queued')"`; poll as in step 2 (one run of this analysis at a time: insert each of steps 9 to 11 only after the previous run finished, because one active run per analysis is enforced) | Run `failed`; the block's reason mentions a repeated output name |
| 10 | Same as step 9 with id `run_c3` and code `rows = ctx.read(\"nope\")` | Block reason `nope is not an output or a view` |
| 11 | Same as step 9 with id `run_c4`, block type `chart`, code `{"schemaVersion":1,"id":"c","kind":"pie","data":{"datasetId":"pending"}}` | Block reason `Chart spec is not valid`; `details` is non-empty |
| 12 | Read the service console output | No line contains `output(` or `ctx.read`; block lines carry block id and elapsed |
| 13 | `pnpm --filter @helios/ui check` | Exit 0 |
| 14 | Append a space at the end of `packages/ui/schemas/chart-spec.v1.json`; `pnpm --filter @helios/ui check`; then `git -C /home/andres/Helios/titration/.claude/worktrees/analysis-runs checkout -- packages/ui/schemas/chart-spec.v1.json` | The check fails while the file is edited; the checkout restores it |
| 15 | `pnpm --filter @titration/titration check` and `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
