# Validation 05 · Thinking, steps and sources events

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Ticket: `05-thinking-steps-and-sources-events`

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
| 3 | `ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant pnpm --filter @titration/assistant test:e2e --reporter=verbose` | Exit code 0; the verbose output names passing tests whose titles contain `thinking`, `sources` and `label` |
| 4 | `curl -s -N -X POST http://localhost:3010/conversations/val-5/turns $H -d '{"text":"Think step by step about why a laboratory result can still be pending when a patient is discharged, then answer in two sentences.","context":{"page":{"path":"/","label":"Home"}}} ' \| tee /tmp/val5.txt` | Ends with `event: done` whose `data:` contains `"status":"answered"` and a `"thinkingMs":` number; finishes within 90 seconds |
| 5 | `grep -c "^event: sources" /tmp/val5.txt` | 0 |
| 6 | `curl -s http://localhost:3010/conversations/val-5 $H` | The single turn has `"steps":[]`, `"sources":null`, a string `thinking` and a numeric `thinkingMs`; if the stream of step 4 had any `event: thinking` line, `thinking` is non-empty and `thinkingMs` > 0 |
| 7 | Read the service terminal output since step 4 | No log line contains the words `step by step`; one `assistant.turn` line has `thinkingMs` |
| 8 | `grep -c -E "label" services/assistant/src/conversation/tools/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the background service (kill the process started in Setup)
docker rm -f titration-validate-pg
rm -f /tmp/val5.txt
```
