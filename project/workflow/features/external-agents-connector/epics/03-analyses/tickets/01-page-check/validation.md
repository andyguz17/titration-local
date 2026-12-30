# Validation 01 · The page is checked before it is written

Feature: `external-agents-connector` · Epic: `03-analyses` · Ticket: `01-page-check`

## Setup

```
The stack of slot 3 and the connector at http://localhost:3320 are up (the orchestrator starts them).
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | GET http://localhost:3320/health | `upstreams.renderer` is `available` |
| 2 | The steps of `03-analyses/02-create-and-change` that send a broken page | Covered there: the page is refused before it is written |

## Pass

Every step's "Expect" matched.

## Fail

Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
