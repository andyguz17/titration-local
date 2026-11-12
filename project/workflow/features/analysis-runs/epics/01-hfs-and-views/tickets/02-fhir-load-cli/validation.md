# Validation 02 · The fhir-load development CLI

Feature: `analysis-runs` · Epic: `01-hfs-and-views` · Ticket: `02-fhir-load-cli`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`.

```sh
# HFS standalone: the exact `docker run` of services/titration/README.md, section "HFS", with --name titration-hfs-validate and host port 5171
pnpm install --frozen-lockfile
```

Ready when: `curl -s http://localhost:5171/health` answers 200 with `"service":"hfs"`.

## Preconditions

- Docker Desktop is running. Port 5171 is free before starting HFS.
- `packages/fhir-load/README.md` exists and documents `generate`, `load` and how to build a `sql-query` Library request for `$sql-run` (a curl example). If it does not, report `step 0: README missing`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Read the first line of `packages/fhir-load/README.md` | It says the package is a development tool and not part of the product or the deployment |
| 2 | `pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out` | Exit 0; the folder holds `01-views.json` and `02-northgate-tpad.json`, both valid JSON with `"resourceType":"Bundle"` and `"type":"transaction"` |
| 3 | `pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out2`; compare both files with `cmp` (or `fc /b`) against the ones of step 2 | Byte-identical |
| 4 | `pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health` | Exit 0; one line per bundle with an accepted count (7 for the first); the last line is `Loaded` |
| 5 | `curl -s -H "X-Tenant-ID: northgate-health" "http://localhost:5171/ViewDefinition?_count=50"` | 200; a Bundle with at least 6 entries whose `name` values include `encounters`, `lab_orders`, `lab_results`, `lab_reports`, `test_catalog`, `providers` |
| 6 | Run the README's curl example for `$sql-run` with the SQL `select count(*) as n from v_pending_at_discharge` against `http://localhost:5171` and the Organization header | 200; the result has one row whose `n` is between 2500 and 5000 |
| 7 | `pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health` again | Exit 0; output says the bundles were already loaded; repeating step 6 gives the same `n` |
| 8 | `pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5199 --organization northgate-health` | Exit code is not 0; one line names the connection failure |
| 9 | `git -C /home/andres/Helios/titration/.claude/worktrees/analysis-runs status --short packages/fhir-load/out packages/fhir-load/out2` | Prints nothing (both folders are ignored) |
| 10 | `pnpm --filter @titration/fhir-load check` and `pnpm --filter @titration/fhir-load test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-hfs-validate
```
