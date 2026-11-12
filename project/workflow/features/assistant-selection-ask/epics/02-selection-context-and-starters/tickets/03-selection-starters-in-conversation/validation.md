# Validation 03 · Selection starters in the Conversation

Feature: `assistant-selection-ask` · Epic: `02-selection-context-and-starters` · Ticket: `03-selection-starters-in-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

```sh
docker run --name titration-pg-selask -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5491:5432 -d postgres:17
docker run --name assistant-pg-selask -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5492:5432 -d postgres:17
docker run -d --name titration-hfs-selask -p 5176:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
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
- `SELECT_B8` is the browser_evaluate function of validation `01-selection-bar/04`: `() => { const root = document.getElementById('block-tests-pending-at-discharge-b8'); const el = [...root.querySelectorAll('li, p')].find(e => e.textContent.includes('Friday review')); const r = document.createRange(); r.selectNodeContents(el); const s = getSelection(); s.removeAllRanges(); s.addRange(r); document.dispatchEvent(new Event('selectionchange')); return s.toString(); }`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests whose titles contain `selection starters` |
| 2 | Open http://localhost:5184/analyses/tests-pending-at-discharge/document; browser_evaluate `SELECT_B8`; press `Control+i`; take a snapshot | The dock shows a heading `Ask about the selected text`, the text `Answers stay here.`, and exactly four starters in order: `Cite the run`, `Explain this passage`, `Rewrite it`, `Make it shorter` |
| 3 | List the network requests made since step 2 | One request to `/api/assistant/catalog?page=analysis-document&selection=text` answered 200 |
| 4 | Type `/` in the composer; take a snapshot | The slash menu lists the commands `/explain-passage`, `/rewrite-passage`, `/shorten-passage` and `/cite-run` (the menu shows `/name` plus the description, not the starter text) among the page's commands |
| 5 | Press `Escape`; click `Remove Selected text from context`; take a snapshot | The heading reads `Ask about this page`; the four selection starters are gone; the page's starters show |
| 6 | Close the Assistant; browser_evaluate `SELECT_B8`; press `Control+i`; click the starter `Explain this passage`; wait until the composer's `Send` is back (up to 60 s); take a snapshot | A question `Explain this passage` and an answer whose text contains `Friday` or `pending` |
| 7 | `curl -s http://localhost:3010/conversations $H` and take the id of the newest Conversation; `curl -s http://localhost:3010/conversations/<id> $H` | The summary's `selection` is `{"kind":"text","id":"tests-pending-at-discharge-b8","label":"Selected text"}`; the turn's `context.selection.excerpt` contains `Friday review` and its `command` is `explain-passage` |
| 8 | Read the Assistant terminal output since step 6 | No line contains `Friday review`; the `assistant.turn` line has `selectionKind` `text` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three dev servers
docker rm -f titration-pg-selask assistant-pg-selask titration-hfs-selask
```
