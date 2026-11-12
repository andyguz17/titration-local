# Validation 04 · Model call logging

Feature: `assistant-strands-harness` · Epic: `01-assistant-answers` · Ticket: `04-model-call-logging`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install
dotnet user-secrets set "Parameters:anthropic-api-key" "<a real Anthropic key from the environment>" --project apphost/apphost.cs
cd apphost && aspire run
```

Run the `dotnet user-secrets` line from the repository root. Docker must be running: conversations live in PostgreSQL, so the Assistant runs under Aspire. Open `https://localhost:17040`.

Ready when: `GET http://localhost:3000/health` answers 200 with `"configured":true` and `"database":"available"`.

The service log is the console log of the `assistant` resource in the dashboard; copy it into `assistant.log` when a step says to search it.

## Preconditions

- Docker runs. A valid `ANTHROPIC_API_KEY` is available; otherwise report `step 0: no API key available`.
- `H` stands for `-H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -N -X POST http://localhost:3000/conversations/log-1/messages H -d "{\"text\":\"Reply with exactly the word READY and nothing else.\"}"` | Stream ends with `event: done` |
| 2 | `curl -s -N -X POST http://localhost:3000/conversations/log-2/messages H -d "{\"text\":\"Reply with exactly the word AGAIN and nothing else.\"}"` | Stream ends with `event: done` |
| 3 | Search `assistant.log` for `assistant.model_call` | Exactly 2 lines; one contains `"conversationId":"log-1"`, the other `"conversationId":"log-2"`; both contain `"organizationId":"northgate-health"`, `"userId":"andy"`, `"model":"claude-haiku-5-5"`, an integer `inputTokens` > 0, an integer `outputTokens` > 0, an integer `durationMs`, `"outcome":"ok"` |
| 4 | Search `assistant.log` for `READY` and for `AGAIN` | Neither found |
| 5 | Stop Aspire, run `dotnet user-secrets set "Parameters:anthropic-api-key" "invalid-key" --project apphost/apphost.cs` from the repository root, run `cd apphost && aspire run`, wait for health 200, copy the `assistant` console log into `assistant-invalid.log`; `curl -s -N -i -X POST http://localhost:3000/conversations/log-3/messages H -d "{\"text\":\"hi\"}"` | Status 200 with `text/event-stream`; the last event is `event: error` with `"code":"authentication"` |
| 6 | Search `assistant-invalid.log` for `assistant.model_call` | One line with `"conversationId":"log-3"`, `"outcome":"error"`, `"errorCode":"authentication"`; the string `invalid-key` does not appear anywhere in the file |
| 7 | `pnpm --filter @titration/assistant check`, `test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
Stop aspire run with Ctrl+C.
Set the `anthropic-api-key` user secret back to the real key.
Delete assistant.log and assistant-invalid.log.
```
