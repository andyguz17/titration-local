# Validation 02 · Correlation id and turn logs

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Ticket: `02-correlation-and-turn-logs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
PORT=3010 pnpm --filter @titration/assistant start
```

Run the second command in the background from the worktree root, with no `ANTHROPIC_API_KEY` and no `ASSISTANT_DATABASE_URL` in its environment. Ready when: `curl -s -o /dev/null -w "%{http_code}" http://localhost:3010/health` prints `200`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` | Exit code 0 |
| 2 | `pnpm --filter @titration/assistant test` | Exit code 0 |
| 3 | `pnpm --filter @titration/assistant test:e2e` | Exit code 0 |
| 4 | `curl -s -i -X POST http://localhost:3010/conversations/demo-1/messages -H "Content-Type: application/json" -H "X-User-Id: andy" -H "X-Correlation-Id: corr-1" -d '{"text":"Hello"}'` | Status line `400`; a header line `X-Correlation-Id: corr-1` (any letter case); body contains `"code":"missing_header"` and `"correlationId":"corr-1"` |
| 5 | `curl -s -i -X POST http://localhost:3010/conversations/demo-1/messages -H "Content-Type: application/json" -H "X-User-Id: andy" -d '{"text":"Hello"}'` | Status `400`; the `X-Correlation-Id` header value is non-empty and the same string appears as `"correlationId":"<value>"` in the body |
| 6 | `curl -s -i http://localhost:3010/health` | Status `200`; an `X-Correlation-Id` header is present |
| 7 | `curl -s -i -X POST http://localhost:3010/conversations/demo-1/messages -H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-Correlation-Id: corr-2" -d '{"text":"SECRETWORD"}'` | Status `503`; body contains `"code":"assistant_unavailable"` and `"correlationId":"corr-2"` |
| 8 | Read the service terminal output since step 7 | The string `SECRETWORD` does not appear |
| 9 | `grep -c "assistant.turn" services/assistant/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the background service (kill the process started in Setup)
```
