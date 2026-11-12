# Validation 02 · Approval creates the analysis

Feature: `analysis-plans` · Epic: `03-describe-it` · Ticket: `02-approval-creates-the-analysis`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (load it in that terminal from the file `C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt`, e.g. PowerShell `$env:ANTHROPIC_API_KEY = (Get-Content "C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt" -Raw).Trim()`; never print it).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true Documents__Path=C:/Users/andyg/AppData/Local/Temp/titration-documents-validate pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp ASSISTANT_TITRATION_URL=http://localhost:5162 pnpm --filter @titration/assistant dev
services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Containers: if `docker ps` already shows a container with one of these names on its port, reuse it and skip its `docker run` line; never remove a container you did not start. Last four in the background. Ready when: `curl -s http://localhost:5162/health` has `"hfs":"ready"` and `"documents":"ready"`, `curl -s http://localhost:3010/health` has `"mcp":"available"`, `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160, 3010 and 5184 free. Browser 1440 × 900.
- `policy.md` in the scratchpad containing `Potassium is retested after 12 hours.`
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `T` means `http://localhost:5162/analyses`.
- `N0` is the number of `items` in `curl -s $T $H` before step 6.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/titration check` then `test`; `pnpm --filter @titration/mcp check` then `test`; `pnpm --filter @titration/assistant check` then `test`; `pnpm --filter @titration/web check` then `test` | All exit 0 |
| 2 | `curl -s -i -X POST $T $H -H "Idempotency-Key: val-create-1" -d '{"name":"Created by curl","periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"All"}'` | 201 with `"title":"Created by curl"`, `"blocks":[]`; note `id` as `A1` |
| 3 | Repeat step 2 exactly | 200 with the same `id` `A1` |
| 4 | `curl -s -i -X POST $T $H -H "Idempotency-Key: val-create-2" -d '{"name":"  ","periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"All"}'` | 400 with `Name is required` |
| 5 | `curl -s -i -X POST $T $H -d '{"name":"No key","periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"All"}'` | 400 with `"code":"idempotency-key-required"` |
| 6 | Open http://localhost:5184/analyses/new?start=describe; type `Which send-out tests come back after the patient is discharged, and from which reference labs?`; attach `policy.md`; click `Draft the analysis`; wait up to 180 s for the box with `Reject` | The box shows a name line and steps |
| 7 | Click the approve button (`Approve plan` or `Accept`) | Within 60 s the Conversation shows a line starting `Created ` ending in ` · Open`, and the browser URL is `/analyses/<id>/editor`; the head shows the same name; the composer chip reads `On <name> · Editor`. Note the id as `A2` |
| 8 | Wait until the composer shows `Send` again (up to 240 s) | The Editor lists at least one block; the Conversation shows one line per step done |
| 9 | `curl -s $T/$A2/documents $H` | One item named `policy.md` |
| 10 | `curl -s "http://localhost:3010/conversations" $H`; find the Conversation whose page is `/analyses/new` or `A2`; `curl -s http://localhost:3010/conversations/<id> $H` | One turn `stopped` with `plan.reason` `moved` and a later turn with `plan.continuedFrom` set whose steps are all `done` |
| 11 | Open http://localhost:5184/analyses/new?start=describe in a new tab; type `How long do ED troponin results take, by hour of the day?`; click `Draft the analysis`; wait for the box with `Reject`; click `Reject` | The Conversation answers that nothing was created (contains `nothing` or `not created`) |
| 12 | `curl -s $T $H` | `items` count equals `N0 + 1` (only `A2` was added by steps 6 to 11) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the four servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
rm -rf C:/Users/andyg/AppData/Local/Temp/titration-documents-validate
```
