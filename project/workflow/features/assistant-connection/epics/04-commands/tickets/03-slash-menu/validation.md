# Validation 03 · Slash menu

Feature: `assistant-connection` · Epic: `04-commands` · Ticket: `03-slash-menu`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_SAMPLE_COMMANDS=true ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Third and fourth in the background, `ANTHROPIC_API_KEY` exported. Ready when: `curl -s http://localhost:3010/health` contains `"database":"available"` and `"configured":true`, and `http://localhost:5184` answers 200.

## Preconditions

- The database is empty; the browser profile has no storage for localhost:5184.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `Answers here`, `No commands here`, `unavailable` and `command` |
| 2 | Open http://localhost:5184; press Control+j; click "New conversation"; type `/` in the message box; take a snapshot | A listbox named `Commands` is shown above the composer with, in this order, the group `Answers here` holding `/explain`, the group `Proposes in the page` holding `/propose-sample`, the group `Does now` holding `/do-sample`; a foot line containing `Set per role in Admin` |
| 3 | Type `ex` (the box now reads `/ex`); take a snapshot | Only `/explain` is listed |
| 4 | Press Enter; take a snapshot | The listbox is gone and the message box reads `/explain ` |
| 5 | Type `the pending rate in one sentence`; press Enter; wait until `Send` is back (up to 60 s); take a snapshot | The question `/explain the pending rate in one sentence` is shown with answer text under it; no dashed box; no `data as of` |
| 6 | `curl -s http://localhost:3010/conversations -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"`, then `GET` that conversation with the same headers | The turn has `"command":{"name":"explain","policy":"answers"}` |
| 7 | Type `/zzz hello`; press Enter; wait until `Send` is back (up to 60 s); then `GET` the conversation again | The new turn has `"command":null` and `"status":"answered"` |
| 8 | Stop the assistant server; reload the page; press Control+j; click "New conversation"; type `/`; take a snapshot | The listbox shows the line `Commands are unavailable; plain questions still work` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both background servers (the assistant one if still running)
docker rm -f titration-validate-pg
```
