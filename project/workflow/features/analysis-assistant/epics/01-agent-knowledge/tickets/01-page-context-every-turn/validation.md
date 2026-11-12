# Validation 01 · Page context on every turn

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Ticket: `01-page-context-every-turn`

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

Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"` and `"configured":true`; `curl -s http://localhost:5162/health` answers 200; `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5487, 5488, 5172, 5162, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.
- The seeded analysis `pending-by-weekday` exists (`curl -s $H http://localhost:5162/analyses/pending-by-weekday` answers 200 with `"name":"Pending by Weekday"`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `analysis-editor` and `On Pending by Weekday` |
| 2 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests with titles containing `context` and `one context block` |
| 3 | Open http://localhost:5184/analyses/pending-by-weekday/editor; press Control+j; click "New conversation"; take a snapshot | The composer chip reads `On Pending by Weekday · Editor` |
| 4 | Navigate to http://localhost:5184/analyses/pending-by-weekday/runs; take a snapshot | The chip reads `On Pending by Weekday · Runs` |
| 5 | Navigate to http://localhost:5184/analyses; take a snapshot; then to http://localhost:5184/; take a snapshot | `On Analyses`, then `On Home` |
| 6 | Back on http://localhost:5184/analyses/pending-by-weekday/editor, in the Conversation type `Which analysis am I looking at? Answer with its name only.`; press Enter; wait until `Send` is back (up to 60 s); take a snapshot | The answer contains `Pending by Weekday` |
| 7 | `curl -s http://localhost:3010/conversations $H`, take the id of the newest conversation, then `curl -s http://localhost:3010/conversations/<id> $H` | The turn has `"context":{"page":{"path":"/analyses/pending-by-weekday/editor","label":"Pending by Weekday · Editor","kind":"analysis-editor"},"item":{"id":"pending-by-weekday","kind":"analysis","label":"Pending by Weekday"}}` |
| 8 | `curl -s -o /dev/null -w "%{http_code}" -X POST http://localhost:3010/conversations/val-ctx/turns $H -d '{"text":"hi","context":{"page":{"path":"/x","label":"X","kind":"nowhere"}}}'` | `400`; the body (repeat without `-o`) contains `nowhere` |
| 9 | `curl -s "http://localhost:3010/catalog?page=analysis-editor" $H` | 200; the commands are the page kind's own starters, `explain-analysis`, `add-block` and `run-and-compare` (ticket 04-assistant-in-analysis/01 gives the analysis pages their own starters instead of `explain`) |
| 10 | Read the assistant terminal output since step 6 | No line contains `Pending by Weekday`; the `assistant.turn` line of that turn has `pageKind` `analysis-editor` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three dev servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
