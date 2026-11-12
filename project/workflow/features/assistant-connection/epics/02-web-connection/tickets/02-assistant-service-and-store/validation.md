# Validation 02 · Assistant service functions and the store

Feature: `assistant-connection` · Epic: `02-web-connection` · Ticket: `02-assistant-service-and-store`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Third and fourth commands in the background from the worktree root, `ANTHROPIC_API_KEY` exported. Ready when: `curl -s http://localhost:3010/health` contains `"database":"available"` and `"configured":true`, and `curl -s -o /dev/null -w "%{http_code}" http://localhost:5184` prints `200`.

## Preconditions

- The database is empty; the browser profile has no storage for localhost:5184.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` | Exit code 0 |
| 2 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; passing tests in a file whose path contains `stores/assistant` with titles containing `creates`, `thinking`, `done`, `failed`, `not_sent`, `stop`, `retry`; a file whose path contains `services/assistant` with passing tests; the boundary test passed |
| 3 | Open http://localhost:5184 in the browser; press Control+j; click "New conversation"; type `Answer with the single word pong.` in the message box; press Enter; wait up to 60 s | The question appears in the panel and, under it, an answer text containing `pong` |
| 4 | `curl -s http://localhost:3010/conversations -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"` | `conversations` has 1 entry with `"title":"Answer with the single word pong."` and `"turnCount":1` |
| 5 | In the browser, run `Object.keys(localStorage).join(",")` | Contains `titration.assistant.dock.northgate-health`; contains no key starting with `titration.assistant.Northgate` |
| 6 | `grep -rniE "\bchats?\b" apps/web/src/stores/ apps/web/src/services/assistant/` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both background servers
docker rm -f titration-validate-pg
```
