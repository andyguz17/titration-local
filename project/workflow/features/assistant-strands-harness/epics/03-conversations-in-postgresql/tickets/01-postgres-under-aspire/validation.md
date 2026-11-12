# Validation 01 · PostgreSQL under Aspire

Feature: `assistant-strands-harness` · Epic: `03-conversations-in-postgresql` · Ticket: `01-postgres-under-aspire`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
cd apphost && aspire run
```

Give the `anthropic-api-key` parameter any value when asked. Open `https://localhost:17040`.

Ready when: resources `postgres`, `mcp` and `assistant` show Running and `GET http://localhost:3000/health` answers 200 with `"database":"available"`.

## Preconditions

- Docker Desktop is running (`docker ps` works). If not, report `step 0: Docker not available`.
- Port 5432 is free before starting.
- `PG` below stands for the container name printed by `docker ps --filter "name=postgres" --format "{{.Names}}"`.
- The `docker exec` commands below are for Git Bash. In PowerShell 5.1 wrap the whole `sh -c` argument in double quotes and escape the inner double quotes and the `$` with a backtick, as in the PowerShell variant of epic 03 S2.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:3000/health` | 200 with `"status":"ok"` and `"database":"available"` |
| 2 | `docker exec PG sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" psql -U postgres -d assistant -c "\dt"'` | The list includes `conversations`, `messages`, `conversation_state` and `schema_migrations` |
| 3 | `docker exec PG sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" psql -U postgres -d assistant -c "select count(*) from schema_migrations"'` | A number N greater than 0; note it |
| 4 | In the dashboard, stop the `postgres` resource. Poll `curl -s http://localhost:3000/health` every 5 seconds for up to 30 seconds | Reaches `"database":"unavailable"` with `"status":"ok"`; `assistant` still Running |
| 5 | Start `postgres` again from the dashboard. Poll health every 5 seconds for up to 30 seconds | Reaches `"database":"available"`; assistant not restarted |
| 6 | Stop Aspire (Ctrl+C), run `cd apphost && aspire run` again, wait for ready, then repeat step 3 | The same N as in step 3 |
| 7 | Open the `assistant` console logs in the dashboard and search for `assistant.database` | At least two lines, one with `"status":"unavailable"` and a later one with `"status":"available"`; no line contains a password |
| 8 | Open `apphost/README.md` | It has a row for `postgres` with port 5432, says Docker is required, and names the data volume; the assistant row says it references the `assistant` database |
| 9 | Stop Aspire. In a shell with `ANTHROPIC_API_KEY` set and no `ASSISTANT_DATABASE_URL`, run `pnpm --filter @titration/assistant dev`; `curl -s http://localhost:3000/health` | 200 without a `database` field |
| 10 | `pnpm --filter @titration/assistant check`, `test`, `test:e2e` | All exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
Stop the dev server and aspire run with Ctrl+C.
```
