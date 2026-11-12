# Validation 01 · Chart point registered

Feature: `assistant-selection-ask` · Epic: `03-chart-point-selection` · Ticket: `01-chart-point-registered`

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

- Docker Desktop with Linux containers; ports 5491, 5492, 5176, 5162, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`.
- "Click W13" means: in the chart titled `Weekly pending rate`, find the point whose accessible name contains `W13` (browser_find, "the chart point for W13") and click it.
- "The chart Ask button" means the button whose accessible name starts with `Ask about` (the chart names it `Ask about W13, Pending rate V`). The page-level `Ask` button at the top of the Analysis is not it and is ignored in every step.

- Create one finished run first (the Document shows the charts only after a run): `curl -s -X POST -H "X-Organization-Id: northgate-health" -H "Content-Type: application/json" -H "Idempotency-Key: selask-1" -d '{}' http://localhost:5162/analyses/tests-pending-at-discharge/runs`, then poll `GET /analyses/tests-pending-at-discharge/runs/<id>` with the Organization header every 10 seconds until `"status":"ok"` (up to 3 minutes).

- `V` means the value the chart shows at the point W13 once clicked, formatted as the chart formats it (with the current sample data it is `17.4%`; the artboard's 19.9% was illustrative). The chip label is `W13 · V`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests whose titles contain `chart point` |
| 2 | Open http://localhost:5184/analyses/tests-pending-at-discharge/document; scroll to `Weekly pending rate`; take a snapshot | The chart shows; no chart Ask button in the page |
| 3 | Click W13; take a snapshot | The text `V` is shown at the point; exactly one chart Ask button is in the page, next to the chart; the Assistant dock is closed |
| 4 | Click the chart Ask button; take a snapshot | The dock opens; tab `W13 · V`; composer `On` + chip `W13 · V` with a button `Remove W13 · V from context`; heading `Ask about this point`; `Answers stay here.`; starters in order `Explain this point`, `Rows behind it`, `Why it changed`, `Annotate` |
| 5 | Click the starter `Why it changed`; wait until `Send` is back (up to 60 s); take a snapshot | An answer is shown under the question `Why it changed` |
| 6 | `curl -s http://localhost:3010/conversations $H`, take the id of the newest Conversation; `curl -s http://localhost:3010/conversations/<id> $H` | The turn's `context.selection` is exactly `{"kind":"chart-point","id":"tests-pending-at-discharge-b6","label":"W13 · V","excerpt":"Weekly pending rate · W13 · V"}`; the summary's `selection` has `kind` `chart-point` |
| 7 | Close the Assistant (its Close button; the Editor detail is narrow and the chart must stay in the viewport); navigate to http://localhost:5184/analyses/tests-pending-at-discharge/editor; click the row `Weekly pending rate`; click W13; take a snapshot | `V` at the point and one chart Ask button |
| 8 | Click the chart Ask button; take a snapshot | A new tab `W13 · V` with the chip `W13 · V` and the heading `Ask about this point` |
| 9 | Read the Assistant terminal output since step 5 | No line contains `W13 · V` or `Weekly pending rate · W13`; the `assistant.turn` line has `selectionKind` `chart-point` |
| 10 | Stop the web server; start it again without `VITE_ASSISTANT_ENABLED`; open http://localhost:5184/analyses/tests-pending-at-discharge/document; click W13; take a snapshot | No chart Ask button in the page |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three dev servers
docker rm -f titration-pg-selask assistant-pg-selask titration-hfs-selask
```
