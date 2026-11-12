# Validation 04 · Shell client tools: describe the page and navigate

Feature: `analysis-assistant` · Epic: `03-client-tools-and-confirmations` · Ticket: `04-shell-describe-page-and-navigate`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant pnpm --filter @titration/assistant dev
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"`; `curl -s http://localhost:5162/health` answers 200; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `describe_page`, `navigate`, `No analysis named` and `tools of the new page` |
| 2 | Open http://localhost:5184; press Control+j; click "New conversation"; type `Use the describe_page tool and tell me in one sentence which page I am on.`; press Enter; wait until `Send` is back (up to 60 s); take a snapshot | A line `Read the page Home` is shown in the turn; the answer mentions `Home` |
| 3 | Type `Open the analysis Pending by Weekday`; press Enter; wait until `Send` is back (up to 60 s); take a snapshot; read the URL | The URL path is `/analyses/pending-by-weekday/editor` (the Editor may add its own `?segment=` query); the dock is still open with the same conversation; the chip reads `On Pending by Weekday · Editor`; a line `Opened Pending by Weekday · Editor` is shown |
| 4 | Type `Go to its runs`; press Enter; wait until `Send` is back; read the URL | the URL path is `/analyses/pending-by-weekday/runs` (a query string is fine); a line `Opened Pending by Weekday · Runs` |
| 5 | Type `Open the analysis Nope nope`; press Enter; wait until `Send` is back; take a snapshot | A failed step line containing `No analysis named Nope nope`; the answer says it could not find it |
| 6 | `curl -s http://localhost:3010/conversations $H`; take the newest id `X`; `curl -s http://localhost:3010/conversations/$X $H` | The turns have steps named `describe_page` and `navigate` with `"source":"client"`; the `navigate` step of step 3 has `"line":"Opened Pending by Weekday · Editor"` |
| 7 | Press Control+j to close the dock; navigate to http://localhost:5184/analyses; press Control+j; click "New conversation"; type `Describe this page with the tool, one sentence.`; press Enter; wait until `Send` is back | A line `Read the page Analyses`; `GET /conversations/<newest>` shows a `describe_page` step with `"source":"client"` and `"outcome":"ok"`, and the turn's `context.page.kind` is `analyses` with no `item` (tool results are never stored on steps) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three dev servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
