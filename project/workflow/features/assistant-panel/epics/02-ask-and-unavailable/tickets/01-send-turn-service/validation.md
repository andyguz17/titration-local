# Validation 01 · Send turn service

Feature: `assistant-panel` · Epic: `02-ask-and-unavailable` · Ticket: `01-send-turn-service`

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
| 1 | `ls apps/web/src/services/assistant/` | The folder exists and holds at least one `.ts` file and one `.test.ts` file |
| 2 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; a test file under `services/assistant` is listed as passed; the boundary test file is listed as passed |
| 3 | `pnpm --filter @titration/web check` | Exit code 0 |
| 4 | `grep -rniE "fetch\(|assistantHttp" apps/web/src/services/assistant/ --include=*.ts --exclude=*.test.ts` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
