# Validation 01 · Update analysis name

Feature: `analysis-plans` · Epic: `02-plan-in-the-service` · Ticket: `01-update-analysis-name`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (load it in that terminal from the file `C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt`, e.g. PowerShell `$env:ANTHROPIC_API_KEY = (Get-Content "C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt" -Raw).Trim()`; never print it).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp pnpm --filter @titration/assistant dev
```

Containers: if `docker ps` already shows a container with one of these names on its port, reuse it and skip its `docker run` line; never remove a container you did not start. Last three in the background. Ready when: `curl -s http://localhost:5162/health` answers 200, `curl -s http://localhost:5160/health` answers 200, `curl -s http://localhost:3010/health` has `"mcp":"available"`.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160 and 3010 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `T` means `http://localhost:5162/analyses/pending-by-weekday`; `C` means `{"page":{"path":"/","label":"Home","kind":"home"}}`; `U` means `http://localhost:3010/conversations/val-rename`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/titration check` then `pnpm --filter @titration/titration test` | Both exit 0; passing tests whose names contain `UpdateAnalysis` (one known failure does not count: `ExecutionFailureTests.Lost_cleanup_acknowledgement...` in Transforms, a Windows-only failure that predates this feature; any other failing test is a FAIL) |
| 2 | `pnpm --filter @titration/mcp check` then `pnpm --filter @titration/mcp test`; `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test` | All exit 0 |
| 3 | `curl -s $T $H` | Note `"title"` (the response field for the name) as `N0` and the `parameters` object as `P0` |
| 4 | `curl -s -i -X PUT $T $H -d '{"name":"Pending by weekday v2"}'` | 200 with `"title":"Pending by weekday v2"` (the response calls the name `title`) and parameters equal to `P0` |
| 5 | `curl -s $T $H` | `"title":"Pending by weekday v2"` |
| 6 | `curl -s -i -X PUT $T $H -d '{"name":"   "}'` | 400 with `"code":"validation-failed"` and `Name is required` |
| 7 | `curl -s -i -X PUT $T $H -d '{}'` | 400 with `"code":"validation-failed"` |
| 8 | `curl -s -i -X PUT $T $H -d '{"periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"all"}'` | 200; `parameters` shows `2026-07-01`, `2026-09-30`, `all` (service lines are stored by their lowercase id); `"title":"Pending by weekday v2"` |
| 9 | `curl -s -i -X PUT $T/parameters $H -d '{"periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"all"}'` | 404 or 405 |
| 10 | `curl -s http://localhost:3010/capabilities $H` | Contains `titration_update_analysis`; does not contain `titration_set_parameters` |
| 11 | `curl -s -N -X POST $U/turns $H -d '{"text":"Use titration_update_analysis to rename the analysis pending-by-weekday to Pending by weekday v3. If it asks for confirmation, I accept.","context":'"$C"'}'`; if the stream ends with `paused` and reason `confirmation`, read the turn id `T` and `callId` `K` from `curl -s $U $H` and run `curl -s -N -X POST $U/turns/$T/resume $H -d '{"callId":"'"$K"'","decision":"accept","context":'"$C"'}'` | A `tool.started` with `"name":"titration_update_analysis"` and a `tool.finished` whose line contains `Renamed to Pending by weekday v3`; ends `done` |
| 12 | `curl -s $T $H` | `"title":"Pending by weekday v3"` |
| 13 | Read the titration terminal output since step 4 | Lines mention `pending-by-weekday` and `name`; no line contains `Pending by weekday v2` or `v3` |
| 14 | `grep -rn "set_parameters\|analyses/[^\"]*/parameters\"" services apps/web/src --include=*.cs --include=*.ts --include=*.tsx --include=*.md -l` | No file (excluding `node_modules`, `bin`, `obj`, `dist`); the web page folders `pages/sources/parameters` and `pages/transforms/parameters` are unrelated and must not match |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
