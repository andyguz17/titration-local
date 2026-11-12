# Epic 03 · Conversations in PostgreSQL

Feature: `assistant-strands-harness` · Status: see `state.json`

## Goal

Conversations and their messages are stored in PostgreSQL, the project's database, running as a container under Aspire. The Assistant reads and writes them there, scoped to Organization and user; the file-based sessions of epic 01 are removed. `/health` reports the database state and the service keeps starting when the database is down. The decision is recorded as ADR 0011.

## Why this is one testable unit

Observable through the Aspire dashboard (the `postgres` resource and the assistant's health), `curl` (health, messages, history) and one SQL count run against the container. A person can see that a message sent through the API appears as rows in the database and comes back after the assistant restarts.

## Start

```sh
pnpm install
cd apphost && aspire run
```

Docker must be running. Open the dashboard at `https://localhost:17040`. Ready when: resources `postgres`, `mcp` and `assistant` show Running and `http://localhost:3000/health` answers 200 with `"database":"available"`.

## Scenarios

### S1 · Health reports the database

- Given: Aspire runs with every resource healthy
- When: `GET http://localhost:3000/health`
- Then: 200 with `"database":"available"`

### S2 · A conversation lands in the database

- Given: as S1
- When: send `curl -N -X POST http://localhost:3000/conversations/pg-1/messages -H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -d "{\"text\":\"Reply with exactly the word STORED.\"}"` and wait for `event: done`; then run, in Git Bash, `docker ps --filter "name=postgres" --format "{{.Names}}"` to get the container name and `docker exec <container> sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" psql -U postgres -d assistant -c "select organization_id, user_id, count(*) from messages where conversation_id = '\''pg-1'\'' group by 1,2"'`
- Then: one row with `northgate-health`, `andy` and count `2`
- PowerShell variant of the query: ``docker exec <container> sh -c "PGPASSWORD=\`"`$POSTGRES_PASSWORD\`" psql -U postgres -d assistant -c \`"select organization_id, user_id, count(*) from messages where conversation_id = 'pg-1' group by 1,2\`""``

### S3 · The history comes from the database and survives a restart

- Given: S2 was run
- When: restart the `assistant` resource from the dashboard, wait for health 200, then `GET http://localhost:3000/conversations/pg-1` with the two headers
- Then: 200 with two messages, the first `role` `user`, the second `role` `assistant` with `text` containing `STORED`

### S4 · No files are written any more

- Given: S2 was run
- When: look in `services/assistant` for a sessions folder (`.agent/sessions` or the folder configured in epic 01)
- Then: it does not exist, and `services/assistant/README.md` no longer mentions a sessions folder

### S5 · Degraded without the database

- Given: as S1
- When: stop the `postgres` resource from the dashboard, wait until `GET /health` shows `"database":"unavailable"`, then the POST of S2 with conversation id `pg-2`
- Then: health is still 200 with `"status":"ok"`; the POST answers 503 with `"code":"conversation_store_unavailable"`; the assistant resource stays Running

### S6 · The decision is recorded

- Given: the repository checkout
- When: open `docs/decisions/0011-postgresql-for-service-persistence.md` and `docs/decisions/README.md`
- Then: the record exists with Status Proposed and the four fixed sections; the index table has a row for 0011

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-postgres-under-aspire` | L | `01-assistant-answers/02-send-message-stream` | PostgreSQL resource in Aspire, typed connection in the assistant, schema for conversations and messages, `database` in `/health` |
| `02-postgres-conversation-store` | L | `01-postgres-under-aspire`, `01-assistant-answers/03-get-conversation` | The harness stores and resumes conversations from PostgreSQL; `GET` reads from there; file sessions removed; 503 when the store is down |
| `03-decision-record-postgresql` | S | `02-postgres-conversation-store` | ADR 0011 and its index row |
