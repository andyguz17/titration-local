# Validation 01 · Ask entry points and "On this analysis"

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Ticket: `01-ask-entry-points-and-on-this-analysis`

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

- Ports 5487, 5488, 5172, 5162, 3010 and 5184 free. Browser 1440 × 900. The assistant database is empty.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose`; `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test` | All exit 0; web tests with titles containing `Ask`, `Ask to add` and `On this analysis` pass |
| 2 | Open http://localhost:5184/analyses/pending-by-weekday/editor; take a snapshot | The head has an enabled button `Ask` |
| 3 | Click `Ask`; take a snapshot | The dock is open on a new Conversation; the chip reads `On Pending by Weekday · Editor`; the message box is focused with the placeholder `Start a new Conversation about this analysis`; the starters include `Explain this analysis` and `Run it and tell me what changed` |
| 4 | Type `Say hi in one word.`; press Enter; wait until `Send` is back (up to 60 s) | An answer arrives |
| 5 | Close the dock (Control+j); click the second block row; click its `Ask to add` action; take a snapshot | The dock is open on a new Conversation; the message box reads `Add a block after block 2: ` |
| 6 | Type `a note`; press Enter; wait until `Send` is back | An answer arrives (any) |
| 7 | Navigate to http://localhost:5184/; press Control+j; click "New conversation"; type `Say hi in one word.`; press Enter; wait until `Send` is back | An answer arrives |
| 8 | Navigate to http://localhost:5184/analyses/pending-by-weekday/editor; press Control+j; open `All conversations`; take a snapshot | Groups `On this analysis 2` and `Elsewhere 1` |
| 9 | `curl -s http://localhost:3010/conversations $H` | Three entries; two have `"item":{"id":"pending-by-weekday"...}`, one has `"item":null` and `"page":{"kind":"home"...}` |
| 10 | Navigate to http://localhost:5184/analyses/pending-by-weekday/runs; press Control+j; click "New conversation"; take a snapshot | The starters include `Why did the last run fail?` |
| 11 | Stop the web dev server; start it again without `VITE_ASSISTANT_ENABLED`; open http://localhost:5184/analyses/pending-by-weekday/editor; take a snapshot | No `Ask` button in the head |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three dev servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
