# Validation 02 · Send message, stream the reply

Feature: `assistant-strands-harness` · Epic: `01-assistant-answers` · Ticket: `02-send-message-stream`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Commands from the public READMEs only. One per line, in order. Run servers in the background.

```sh
pnpm install
dotnet user-secrets set "Parameters:anthropic-api-key" "<a real Anthropic key from the environment>" --project apphost/apphost.cs
cd apphost && aspire run
```

Run the `dotnet user-secrets` line from the repository root. Docker must be running: conversations live in PostgreSQL, so the Assistant runs under Aspire. Open `https://localhost:17040`.

Ready when: `GET http://localhost:3000/health` answers 200 with `"configured":true` and `"database":"available"`.

## Preconditions

- A valid `ANTHROPIC_API_KEY` is available in the environment (the person provides it). If it is not, stop and report `step 0: no API key available`.
- Docker runs. Ports 3000 and 3107 are free.
- `H` below stands for `-H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -N -i -X POST http://localhost:3000/conversations/demo-1/messages H -d "{\"text\":\"Reply with exactly the word READY and nothing else.\"}"` | Status 200; header `Content-Type: text/event-stream`; one or more `event: text` blocks whose `data` JSON `delta` values concatenate to text containing `READY`; the last block is `event: done` with `data` containing `"model":"claude-haiku-5-5"`, a numeric `inputTokens` and a numeric `outputTokens` |
| 2 | Same POST to `demo-1` with text `What single word did you reply with in your previous message? Answer with that word only.` | The concatenated deltas contain `READY`; ends with `event: done` |
| 3 | Restart the `assistant` resource (dashboard, or `aspire resource assistant restart`), wait for health 200, repeat step 2 | The concatenated deltas contain `READY` |
| 4 | Same POST as step 2 but with `-H "X-Organization-Id: other-org"` instead | A stream that ends with `event: done`; the deltas do not contain `READY` (the Assistant says it has no previous message or similar) |
| 5 | `curl -s -i -X POST http://localhost:3000/conversations/demo-1/messages -H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -d "{\"text\":\"hi\"}"` | 400; JSON with `"code":"missing_header"` and `X-User-Id` in `message` |
| 6 | `curl -s -i -X POST "http://localhost:3000/conversations/bad%20id!/messages" H -d "{\"text\":\"hi\"}"` | 400; `"code":"invalid_conversation_id"` |
| 7 | `curl -s -i -X POST http://localhost:3000/conversations/demo-1/messages H -d "{}"` | 400; `"code":"invalid_body"` |
| 8 | `docker ps --filter "name=postgres" --format "{{.Names}}"` to get the container name, then `docker exec <container> sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" psql -U postgres -d assistant -c "select organization_id, user_id, count(*) from messages where conversation_id = '\''demo-1'\'' group by 1,2"'` | One row `northgate-health`, `andy` with a count of at least 4 (steps 1 to 3) |
| 9 | In a shell without `ANTHROPIC_API_KEY`, start a second instance alone: `PORT=3107 pnpm --filter @titration/assistant dev`; then `curl -s -i -X POST http://localhost:3107/conversations/demo-2/messages H -d "{\"text\":\"hi\"}"` | 503; `"code":"assistant_unavailable"` (that instance has no database; the model check answers first) |
| 10 | Search the service terminal output for the key value used in Setup | Not found |
| 11 | `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test`, `pnpm --filter @titration/assistant test:e2e` | All exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
Stop the instance on port 3107 and aspire run with Ctrl+C.
```
