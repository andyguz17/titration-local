# Validation 01 · Selection registry

Feature: `assistant-selection-ask` · Epic: `01-selection-bar` · Ticket: `01-selection-registry`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`.

```sh
pnpm install --frozen-lockfile
```

Ready when: the install ends without errors.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` | Exit code 0 |
| 2 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; the output lists passing tests whose titles contain `selection registry`, among them one about an unregistered kind being refused and one about registering a kind with its slots |
| 3 | `ls apps/web/src/stores/selection.ts apps/web/src/stores/selection.types.ts apps/web/src/stores/selection.test.ts` | The three files exist |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
