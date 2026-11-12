# Validation 03 · Get conversation

Feature: `assistant-strands-harness` · Epic: `01-assistant-answers` · Ticket: `03-get-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install
dotnet user-secrets set "Parameters:anthropic-api-key" "<a real Anthropic key from the environment>" --project apphost/apphost.cs
cd apphost && aspire run
```

Run the `dotnet user-secrets` line from the repository root. Docker must be running: conversations live in PostgreSQL, so the Assistant runs under Aspire. Open `https://localhost:17040`.

Ready when: `GET http://localhost:3000/health` answers 200 with `"configured":true` and `"database":"available"`.

## Preconditions

- Docker runs. A valid `ANTHROPIC_API_KEY` is available; otherwise report `step 0: no API key available`.
- `H` stands for `-H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"`.
- Create the data: `curl -s -N -X POST http://localhost:3000/conversations/hist-1/messages H -d "{\"text\":\"Reply with exactly the word FIRST.\"}"` then `curl -s -N -X POST http://localhost:3000/conversations/hist-1/messages H -d "{\"text\":\"Reply with exactly the word SECOND.\"}"`; both must end with `event: done`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -i http://localhost:3000/conversations/hist-1 -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"` | 200; JSON with `"id":"hist-1"`, `"organizationId":"northgate-health"`, `"userId":"andy"`, a `createdAt`, and `messages` with exactly 4 entries whose `role` values are, in order, `user`, `assistant`, `user`, `assistant`; entry 2 `text` contains `FIRST`, entry 4 `text` contains `SECOND`; every entry has `createdAt` |
| 2 | Same GET with `-H "X-Organization-Id: other-org"` | 404; `"code":"conversation_not_found"` |
| 3 | `curl -s -i http://localhost:3000/conversations/never-made -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"` | 404; `"code":"conversation_not_found"` |
| 4 | `curl -s -i http://localhost:3000/conversations/hist-1` | 400; `"code":"missing_header"` |
| 5 | Restart the `assistant` resource (dashboard, or `aspire resource assistant restart`), wait for health 200, repeat step 1 | Same result as step 1 |
| 6 | `pnpm --filter @titration/assistant check`, `test`, `test:e2e` | All exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
Stop aspire run with Ctrl+C.
```
