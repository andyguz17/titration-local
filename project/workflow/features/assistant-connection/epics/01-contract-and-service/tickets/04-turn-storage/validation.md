# Validation 04 · Turn storage and the turns endpoint

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Ticket: `04-turn-storage`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
```

Run the third command in the background from the worktree root with `ANTHROPIC_API_KEY` exported (inherited from the shell). Ready when: `curl -s http://localhost:3010/health` prints a body containing `"database":"available"` and `"configured":true` (retry every 5 seconds for up to 60 seconds).

Headers `H`: `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Preconditions

- The database is empty (the container was just created).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` | Exit code 0 |
| 2 | `pnpm --filter @titration/assistant test` | Exit code 0 |
| 3 | `ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant pnpm --filter @titration/assistant test:e2e` | Exit code 0 |
| 4 | `curl -s -N -X POST http://localhost:3010/conversations/val-1/turns $H -d '{"text":"Answer with the single word pong.","context":{"page":{"path":"/","label":"Home"}}}'` | The output starts with a line `event: turn` followed by a `data:` line containing `"seq":1`; it contains at least one `event: text`; it ends with `event: done` whose `data:` contains `"status":"answered"`; the whole call finishes within 60 seconds |
| 5 | `curl -s http://localhost:3010/conversations/val-1 $H` | JSON with `"title":"Answer with the single word pong."`, `turns` with 1 entry: `"seq":1`, `"status":"answered"`, a non-empty `answer`, `"thinking":""`, `"steps":[]`, `"sources":null`, `startedAt` and `endedAt` present |
| 6 | Repeat step 4 with `"text":"Repeat the word you just said."` | Stream as in step 4 with `"seq":2` |
| 7 | `curl -s http://localhost:3010/conversations $H` | The entry with `"id":"val-1"` has `"turnCount":2` |
| 8 | `curl -s -w "\n%{http_code}" -X POST http://localhost:3010/conversations/val-1/turns -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "Content-Type: application/json" -d '{"text":"x","context":{"page":{"path":"/","label":"Home"}}}'` | `400`; body contains `"code":"missing_header"` |
| 9 | `curl -s -o /dev/null -w "%{http_code}" -X POST http://localhost:3010/conversations/val-1/messages $H -d '{"text":"x"}'` | `404` |
| 10 | `grep -c "/messages" services/assistant/README.md` | 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the background service (kill the process started in Setup)
docker rm -f titration-validate-pg
```
