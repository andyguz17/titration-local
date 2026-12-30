# Validation 02 · Behind the door

Feature: `external-agents-connector` · Epic: `01-door` · Ticket: `02-behind-the-door`

## Setup

```
The stack of slot 3 and the connector at http://localhost:3320 are up (the orchestrator starts them).
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | GET http://localhost:3320/health | `upstreams.mcp.reachable` and `upstreams.assistant.reachable` are true |
| 2 | In the worktree: `pnpm --filter @titration/connector test` | green, and it names the guides lock and the used-tools contract tests |

## Pass

Every step's "Expect" matched.

## Fail

Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
