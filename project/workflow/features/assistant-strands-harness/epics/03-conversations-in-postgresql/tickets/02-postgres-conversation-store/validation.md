# Validation 02 · PostgreSQL conversation store

Feature: `assistant-strands-harness` · Epic: `03-conversations-in-postgresql` · Ticket: `02-postgres-conversation-store`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
cd apphost && aspire run
```

Give the real `anthropic-api-key` from the environment when asked. Open `https://localhost:17040`.

Ready when: `postgres`, `mcp` and `assistant` show Running and `GET http://localhost:3000/health` answers 200 with `"database":"available"`.

## Preconditions

- Docker runs; a valid `ANTHROPIC_API_KEY` is available; otherwise report step 0 accordingly.
- `H` stands for `-H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"`; `G` stands for `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"`.
- `PG` stands for the container name from `docker ps --filter "name=postgres" --format "{{.Names}}"`.
- The `docker exec` commands below are for Git Bash. In PowerShell 5.1 wrap the whole `sh -c` argument in double quotes and escape the inner double quotes and the `$` with a backtick, as in the PowerShell variant of epic 03 S2.
- Clean start: `docker exec PG sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" psql -U postgres -d assistant -c "delete from messages; delete from conversation_state; delete from conversations;"'`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -N -X POST http://localhost:3000/conversations/pg-1/messages H -d "{\"text\":\"Reply with exactly the word STORED.\"}"` | Ends with `event: done` |
| 2 | `docker exec PG sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" psql -U postgres -d assistant -c "select organization_id, user_id, count(*) from messages where conversation_id = '\''pg-1'\'' group by 1,2"'` | One row: `northgate-health`, `andy`, `2` |
| 3 | `docker exec PG sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" psql -U postgres -d assistant -c "select count(*) from conversations where organization_id='\''northgate-health'\'' and id='\''pg-1'\''"'` and the same for `conversation_state` with `conversation_id='pg-1'` | Both `1` |
| 4 | `curl -s -N -X POST http://localhost:3000/conversations/pg-1/messages H -d "{\"text\":\"What single word did you reply with before? Answer with that word only.\"}"` | Deltas contain `STORED`; ends with `done` |
| 5 | Repeat the count of step 2 | `4` |
| 6 | In the dashboard restart the `assistant` resource; wait for health 200; `curl -s http://localhost:3000/conversations/pg-1 G` | 200; 4 messages with roles `user`, `assistant`, `user`, `assistant`; the second `text` contains `STORED` |
| 7 | `curl -s -i http://localhost:3000/conversations/pg-1 -H "X-Organization-Id: other-org" -H "X-User-Id: andy"` | 404 `"code":"conversation_not_found"` |
| 8 | `curl -s -N -X POST http://localhost:3000/conversations/pg-1/messages -H "Content-Type: application/json" -H "X-Organization-Id: other-org" -H "X-User-Id: andy" -d "{\"text\":\"What single word did you reply with before? Answer with that word only.\"}"` then `docker exec PG sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" psql -U postgres -d assistant -c "select organization_id from conversations where id='\''pg-1'\'' order by 1"'` | The deltas do not contain `STORED`; the query returns two rows, `northgate-health` and `other-org` |
| 9 | Stop `postgres` in the dashboard; poll health until `"database":"unavailable"`; `curl -s -i -X POST http://localhost:3000/conversations/pg-2/messages H -d "{\"text\":\"hi\"}"` and `curl -s -i http://localhost:3000/conversations/pg-1 G` | Both 503 with `"code":"conversation_store_unavailable"` |
| 10 | Search the `assistant` console logs in the dashboard for `"conversationId":"pg-2"` | Not found |
| 11 | Start `postgres` again; poll health until `available` | Reached within 30 seconds |
| 12 | List `services/assistant` for a `.agent/sessions` folder; open `services/assistant/README.md` | No such folder; the README does not mention `ASSISTANT_SESSIONS_DIR` or a sessions folder |
| 13 | `pnpm --filter @titration/assistant check`, `test`, `test:e2e` | All exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker exec PG sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" psql -U postgres -d assistant -c "delete from messages; delete from conversation_state; delete from conversations;"'
Stop aspire run with Ctrl+C.
```
