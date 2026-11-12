# Validation 03 · Conversations: create and list

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Ticket: `03-conversations-create-and-list`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
```

Run the third command in the background from the worktree root, with no `ANTHROPIC_API_KEY` in its environment. Ready when: `curl -s http://localhost:3010/health` prints a body containing `"database":"available"` (retry every 5 seconds for up to 60 seconds).

Headers `H`: `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "Content-Type: application/json"`.

## Preconditions

- The database is empty (the container was just created).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` | Exit code 0 |
| 2 | `pnpm --filter @titration/assistant test` | Exit code 0 |
| 3 | `ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant pnpm --filter @titration/assistant test:e2e` | Exit code 0 |
| 4 | `curl -s -w "\n%{http_code}" -X POST http://localhost:3010/conversations $H -d '{"origin":{"path":"/","label":"Home"}}'` | Last line `201`; the JSON has `id`, `"title":"New conversation"`, `"origin":{"path":"/","label":"Home"}`, `createdAt`, `updatedAt`. Note the `id` as ID1 |
| 5 | Repeat step 4 | `201` with an `id` different from ID1. Note it as ID2 |
| 6 | `curl -s -w "\n%{http_code}" -X POST http://localhost:3010/conversations $H -d '{}'` | `400`; body contains `"code":"invalid_body"` |
| 7 | `curl -s http://localhost:3010/conversations $H` | JSON `conversations` with 2 entries; the first has `id` ID2, `"turnCount":0`, `"title":"New conversation"` |
| 8 | `curl -s http://localhost:3010/conversations -H "X-Organization-Id: other-org" -H "X-User-Id: andy"` | `{"conversations":[]}` |
| 9 | `curl -s http://localhost:3010/conversations/ID1 $H` | JSON with `"title":"New conversation"` and `"origin":{"path":"/","label":"Home"}` |
| 10 | `grep -c -E "GET /conversations\b" services/assistant/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the background service (kill the process started in Setup)
docker rm -f titration-validate-pg
```
