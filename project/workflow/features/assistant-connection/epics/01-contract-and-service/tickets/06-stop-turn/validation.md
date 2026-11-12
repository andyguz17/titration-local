# Validation 06 · Stop a turn

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Ticket: `06-stop-turn`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
```

Run the third command in the background from the worktree root with `ANTHROPIC_API_KEY` exported. Ready when: `curl -s http://localhost:3010/health` prints a body containing `"database":"available"` and `"configured":true` (retry every 5 seconds for up to 60 seconds).

Headers `H`: `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Preconditions

- The database is empty.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` | Exit code 0 |
| 2 | `pnpm --filter @titration/assistant test` | Exit code 0 |
| 3 | `ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant pnpm --filter @titration/assistant test:e2e --reporter=verbose` | Exit code 0; passing tests whose titles contain `stop` |
| 4 | In the background: `curl -s -N -X POST http://localhost:3010/conversations/val-6/turns $H -d '{"text":"Write twenty numbered paragraphs, each of at least sixty words, about laboratory tests pending at discharge.","context":{"page":{"path":"/","label":"Home"}}}' > /tmp/val6.txt` | The command is running |
| 5 | One single Bash invocation, immediately after step 4 (the stop must happen while the model is still writing, so do not split this into several tool calls): `for i in $(seq 1 120); do grep -q "^event: text" /tmp/val6.txt && break; sleep 0.5; done; TURN=$(grep -m1 -A1 "^event: turn" /tmp/val6.txt); TURN=${TURN#*\"id\":\"}; TURN=${TURN%%\"*}; echo "TURN=$TURN"; curl -s -w "\n%{http_code}" -X POST http://localhost:3010/conversations/val-6/turns/$TURN/stop $H; sleep 1; tail -3 /tmp/val6.txt` | Prints a non-empty `TURN=<id>` (note TURN for steps 7 and 9); `202` with body `{"status":"stopped"}`; the last `event:` line of the file is `event: done` and its `data:` contains `"status":"stopped"` |
| 6 | `grep -c "^event: text" /tmp/val6.txt` | A number of at least 1 |
| 7 | `curl -s -w "\n%{http_code}" -X POST http://localhost:3010/conversations/val-6/turns/TURN/stop $H` | `409`; body contains `"code":"turn_not_running"` |
| 8 | `curl -s -w "\n%{http_code}" -X POST http://localhost:3010/conversations/val-6/turns/no-such-turn/stop $H` | `404`; body contains `"code":"turn_not_found"` |
| 9 | `curl -s http://localhost:3010/conversations/val-6 $H` | The turn has `"status":"stopped"`, a non-empty `answer` that does not contain the twentieth paragraph (`20.` absent), and `endedAt` present |
| 10 | Read the service terminal output since step 6 | One `assistant.turn` line with `"outcome":"stopped"` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the background service and the background curl
docker rm -f titration-validate-pg
rm -f /tmp/val6.txt
```
