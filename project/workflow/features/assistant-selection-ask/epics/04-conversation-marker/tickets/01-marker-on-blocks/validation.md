# Validation 01 · Marker on blocks

Feature: `assistant-selection-ask` · Epic: `04-conversation-marker` · Ticket: `01-marker-on-blocks`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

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

- Ports 5491, 5492, 5176, 5162, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: maya" -H "X-User-Role: editor" -H "Content-Type: application/json"` (the web's fixed user is `maya`).
- `CTX` means `"page":{"path":"/analyses/tests-pending-at-discharge/document","label":"Tests Pending at Discharge · Document","kind":"analysis-document"},"item":{"id":"tests-pending-at-discharge","kind":"analysis","label":"Tests Pending at Discharge"}`.
- Two Conversations about block b6 and none about b8, created with curl before the browser steps (each waits for its stream to end, up to 60 s): `curl -s -N -X POST http://localhost:3010/conversations/val-mark-1/turns $H -d '{"text":"Answer with the single word yes.","context":{CTX,"selection":{"kind":"chart-point","id":"tests-pending-at-discharge-b6","label":"W13 · 19.9%","excerpt":"Weekly pending rate · W13 · 19.9%"}}}'` and the same on `val-mark-2` with `"label":"W12 · 19.6%","excerpt":"Weekly pending rate · W12 · 19.6%"`. Then `curl -s http://localhost:3010/conversations $H | jq "[.[] | select(.selection.id==\"tests-pending-at-discharge-b6\")] | length"` answers `2`.

- Create one finished run first (the Document shows the charts only after a run): `curl -s -X POST -H "X-Organization-Id: northgate-health" -H "Content-Type: application/json" -H "Idempotency-Key: selask-1" -d '{}' http://localhost:5162/analyses/tests-pending-at-discharge/runs`, then poll `GET /analyses/tests-pending-at-discharge/runs/<id>` with the Organization header every 10 seconds until `"status":"ok"` (up to 3 minutes).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests whose titles contain `conversation marker` |
| 2 | Open http://localhost:5184/analyses/tests-pending-at-discharge/editor; take a snapshot | The row `Weekly pending rate` contains a button named `2 Assistant conversations`; the row `Interpretation and recommended interventions` contains no button whose name ends with `Assistant conversations` or `Assistant conversation` |
| 3 | List the network requests since step 2 | Exactly one request to `/api/assistant/conversations` (GET) |
| 4 | Navigate to http://localhost:5184/analyses/tests-pending-at-discharge/document; take a snapshot | The section head `Weekly pending rate` contains a button named `2 Assistant conversations`; no other section head has one |
| 5 | Reload the page; take a snapshot | Same as 4 |
| 6 | Press `Control+j`; in All conversations click the Conversation whose title corresponds to `val-mark-1` (the first of the two listed under the analysis); take a snapshot | The marker on `Weekly pending rate` is named `2 Assistant conversations, open` |
| 7 | Close that Conversation's tab (its close control); take a snapshot | The marker is named `2 Assistant conversations` |
| 8 | Stop the web server; start it again without `VITE_ASSISTANT_ENABLED`; open http://localhost:5184/analyses/tests-pending-at-discharge/editor; take a snapshot | No button whose name contains `Assistant conversation` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three dev servers
docker rm -f titration-pg-selask assistant-pg-selask titration-hfs-selask
```
