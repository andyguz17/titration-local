# Validation 01 · Typed configuration and health

Feature: `assistant-strands-harness` · Epic: `01-assistant-answers` · Ticket: `01-typed-configuration-and-health`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Commands from the public READMEs only. One per line, in order. Run servers in the background.

```sh
set ANTHROPIC_API_KEY=test-key-for-validation
pnpm --filter @titration/assistant dev
```

Ready when: `GET http://localhost:3000/health` answers 200.

## Preconditions

- Port 3000 is free.
- A second shell is available where `ANTHROPIC_API_KEY` is not set.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -i http://localhost:3000/health` | Status 200; body contains `"status":"ok"`, `"service":"assistant"`, `"model":{"configured":true,"id":"claude-haiku-5-5"}` |
| 2 | `curl -s -o NUL -w "%{http_code}" http://localhost:3000/` | `404` |
| 3 | Stop the service. In a shell without `ANTHROPIC_API_KEY`, run `pnpm --filter @titration/assistant dev` and read the first lines of output | The service starts; one warning line says the model is not configured; the key is not printed |
| 4 | `curl -s http://localhost:3000/health` | 200 with `"model":{"configured":false,"id":"claude-haiku-5-5"}` |
| 5 | Stop the service. Run `set ASSISTANT_MODEL_ID=claude-sonnet-5-5` then `pnpm --filter @titration/assistant dev`, then `curl -s http://localhost:3000/health` | `"id":"claude-sonnet-5-5"` |
| 6 | Stop the service. Run `set ASSISTANT_MODEL_ID=` (empty) then `pnpm --filter @titration/assistant start` (not `dev`: watch mode keeps running after the app exits) | The process exits with a non-zero code and prints one line naming `ASSISTANT_MODEL_ID` as invalid |
| 7 | Open `apphost/apphost.cs` and `apphost/README.md` in a viewer | `apphost.cs` contains a parameter named `anthropic-api-key` marked secret and wires it to the assistant as `ANTHROPIC_API_KEY`; the README has a row for it |
| 8 | Open `services/assistant/README.md` | Lists `ANTHROPIC_API_KEY`, `ASSISTANT_MODEL_ID`, `ASSISTANT_SKILLS_DIR` and `PORT` with their defaults |
| 9 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test` then `pnpm --filter @titration/assistant test:e2e` | All three exit 0 |
| 10 | `cd apphost && aspire run`; set the `anthropic-api-key` parameter to any value when asked; open `https://localhost:17040` | Resource `assistant` shows Running and `http://localhost:3000/health` answers 200 with `"configured":true` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
Stop the dev server and aspire run with Ctrl+C.
set ASSISTANT_MODEL_ID=
```
