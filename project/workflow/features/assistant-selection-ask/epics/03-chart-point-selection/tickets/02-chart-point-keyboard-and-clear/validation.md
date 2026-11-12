# Validation 02 · Chart point keyboard and clear

Feature: `assistant-selection-ask` · Epic: `03-chart-point-selection` · Ticket: `02-chart-point-keyboard-and-clear`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same servers as validation `03-chart-point-selection/01` (worktree `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`; containers `titration-pg-selask` 5491, `assistant-pg-selask` 5492, `titration-hfs-selask` 5176; Assistant on 3010 with `ANTHROPIC_API_KEY` inherited; Titration on 5162; web on 5184 with `VITE_ASSISTANT_ENABLED=true`).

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

Ready when: `curl -s http://localhost:3010/health` answers 200; `curl -s http://localhost:5162/health` answers 200; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5491, 5492, 5176, 5162, 3010 and 5184 free. Browser 1440 × 900.
- "Click W13" as in validation `03-chart-point-selection/01`.
- `SELECT_B8` as in validation `01-selection-bar/04`.
- "The chart Ask button" and "the selection Ask button" as in validations `03-chart-point-selection/01` and `01-selection-bar/04`: the chart's button has a name starting with `Ask about`; the selection bar's is the `Ask` inside `data-slot="selection-toolbar"`. The Analysis page header's own `Ask` button (next to Publish and Run) is ignored in every step.

- Create one finished run first (the Document shows the charts only after a run): `curl -s -X POST -H "X-Organization-Id: northgate-health" -H "Content-Type: application/json" -H "Idempotency-Key: selask-1" -d '{}' http://localhost:5162/analyses/tests-pending-at-discharge/runs`, then poll `GET /analyses/tests-pending-at-discharge/runs/<id>` with the Organization header every 10 seconds until `"status":"ok"` (up to 3 minutes).

- `V` means the value the chart shows at the point W13 once clicked, formatted as the chart formats it (with the current sample data it is `17.4%`; the artboard's 19.9% was illustrative). The chip label is `W13 · V`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests whose titles contain `chart point keyboard` or `one selection at a time` |
| 2 | Open http://localhost:5184/analyses/tests-pending-at-discharge/document; click W13; press `Control+i`; take a snapshot | The dock opens with a tab `W13 · V` and the chip `W13 · V` |
| 3 | Close the Assistant; click W13; take a snapshot; press `Escape`; take a snapshot | First snapshot: `V` at the point and the chart Ask button. Second: no chart Ask button and no `V` label at the point |
| 4 | Click W13; browser_evaluate `SELECT_B8`; take a snapshot | The selection Ask button, positioned under the selected text; no chart Ask button (its top is below the selection's bottom, as in validation `01-selection-bar/04` step 5); no `V` label at the point |
| 5 | Click W13; take a snapshot; browser_evaluate `() => getSelection().isCollapsed` | The chart Ask button next to the chart and no selection Ask button; `V` at the point; the evaluate returns `true` |
| 6 | Click on the page head title `Tests Pending at Discharge`; take a snapshot | No chart Ask button and no selection Ask button; no `V` label at the point |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three dev servers
docker rm -f titration-pg-selask assistant-pg-selask titration-hfs-selask
```
