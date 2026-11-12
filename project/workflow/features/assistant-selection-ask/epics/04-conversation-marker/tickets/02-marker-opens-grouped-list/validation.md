# Validation 02 · Marker opens the grouped list

Feature: `assistant-selection-ask` · Epic: `04-conversation-marker` · Ticket: `02-marker-opens-grouped-list`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same as validation `04-conversation-marker/01` (worktree `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`; containers `titration-pg-selask` 5491, `assistant-pg-selask` 5492, `titration-hfs-selask` 5176; Assistant on 3010 with `ANTHROPIC_API_KEY` inherited; Titration on 5162; web on 5184 with `VITE_ASSISTANT_ENABLED=true`).

```sh
docker run --name titration-pg-selask -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5491:5432 -d postgres:17
docker run --name assistant-pg-selask -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5492:5432 -d postgres:17
docker run -d --name titration-hfs-selask -p 5176:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5176 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5492/assistant pnpm --filter @titration/assistant dev
ConnectionStrings__titration="Host=localhost;Port=5491;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5176 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"` and `"configured":true`; `curl -s http://localhost:5162/health` answers 200; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports free as above. Browser 1440 × 900.
- `H` and `CTX` as in validation `04-conversation-marker/01`.
- Three Conversations created with curl (each waits for its stream, up to 60 s): `val-mark-1` and `val-mark-2` about block b6 exactly as in validation `04-conversation-marker/01`, plus `val-mark-3` with the same command and `CTX` but without `"selection"` and the text `Answer with the single word yes.`. Then `curl -s http://localhost:3010/conversations $H | jq length` is at least `3`.

- Create one finished run first (the Document shows the charts only after a run): `curl -s -X POST -H "X-Organization-Id: northgate-health" -H "Content-Type: application/json" -H "Idempotency-Key: selask-1" -d '{}' http://localhost:5162/analyses/tests-pending-at-discharge/runs`, then poll `GET /analyses/tests-pending-at-discharge/runs/<id>` with the Organization header every 10 seconds until `"status":"ok"` (up to 3 minutes).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests whose titles contain `grouped on the block` or `marker opens` |
| 2 | Open http://localhost:5184/analyses/tests-pending-at-discharge/editor; click the button named `2 Assistant conversations` on the row `Weekly pending rate`; take a snapshot | The Assistant dock is open on All conversations; the first section reads `On Weekly pending rate` with the count `2` and two items; the second section reads `Elsewhere` and includes the Conversation `val-mark-3` (the one without a selection) |
| 3 | List the network requests since step 2 | No new request to `/api/assistant/conversations` |
| 4 | Type `yes` in the list's search box; take a snapshot; clear it | Items remain only where the title or text matches; the two section labels are unchanged |
| 5 | Click the first item under `On Weekly pending rate`; take a snapshot | That Conversation opens as a tab with its turns |
| 6 | Click the header's All conversations control; take a snapshot | The sections read `On this analysis` and `Elsewhere`; no section reads `On Weekly pending rate` |
| 7 | Click the marker `2 Assistant conversations` again; then navigate to http://localhost:5184/analyses; press `Control+j` if the dock is closed; take a snapshot | The list shows `On this page` (or the usual grouping for `/analyses`) and `Elsewhere`; no section reads `On Weekly pending rate` |
| 8 | Navigate back to http://localhost:5184/analyses/tests-pending-at-discharge/document; click the marker on the section head `Weekly pending rate`; take a snapshot | The first section reads `On Weekly pending rate` with count `2` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three dev servers
docker rm -f titration-pg-selask assistant-pg-selask titration-hfs-selask
```
