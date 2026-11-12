# Validation 01 · The view profile

Feature: `analysis-runs` · Epic: `06-profile-and-pseudonyms` · Ticket: `01-view-profile`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
# HFS standalone: the exact `docker run` of services/titration/README.md, section "HFS", with --name titration-hfs-validate and host port 5171
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5171 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop; ports 5486, 5171, 5162, 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health"`; `V` means `http://localhost:5162/analyses/tests-pending-at-discharge/views`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $H "$V/v_pending_at_discharge/profile"` | 200; `periodColumn` `discharge_ts`; `rows` between 2500 and 5000; `weeks` 13 or 14; `weekly` has `weeks` entries whose `rows` values add up to `rows`; `standsOut` contains `hours_to_result` and a `%`; `columns` has 9 entries each with a numeric `filledPercent`; the `service_line` column's `mostCommon.value` is a non-empty string and `mostCommon.percent` a number |
| 2 | `curl -s $H "$V/test_catalog/profile"` | 200; `periodColumn` null; `weeks` 0; `weekly` empty; `rows` above 0 |
| 3 | `curl -s -o /dev/null -w "%{http_code}" $H "$V/nope/profile"` | `404` |
| 4 | Open http://localhost:5184/analyses/tests-pending-at-discharge/editor?segment=data and click `v_pending_at_discharge` | A section headed "For your parameters" with "Jul 1 – Sep 30 · all service lines"; two tiles labelled Rows and Weeks whose values match step 1; a bar chart with 13 or 14 bars; hovering a bar shows "W<n> · <count>"; a line starting "What stands out:" naming `hours_to_result`; no tile labelled Discharges or Tests |
| 5 | Below it | A table headed "Columns · 9 · how full, and the most common value" with headers Column, Meaning, Filled, Most common; the `service_line` row shows a percentage in Filled and a value with a percentage in Most common; each row has a Break down by this button |
| 6 | Below the columns | The sample rows table is still there with 3 rows |
| 7 | `docker stop titration-hfs-validate`; reload | The Data segment shows "Views are not available right now." with Retry |
| 8 | `docker start titration-hfs-validate`; `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | All exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
