# Validation 01 · Streaming in the HTTP client

Feature: `assistant-connection` · Epic: `02-web-connection` · Ticket: `01-streaming-http-client`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
```

Ready when: the command exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` | Exit code 0 |
| 2 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; the output lists a test file whose path contains `services/http` with passing tests whose titles contain `stream`, `parse` and `abort` |
| 3 | In the output of step 2, find `boundary` | The boundary test file is listed as passed |
| 4 | `grep -rn "EventSource" apps/web/src/services/` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
