# Validation 02 · Text selection registered

Feature: `assistant-selection-ask` · Epic: `01-selection-bar` · Ticket: `02-text-selection-registered`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`.

```sh
pnpm install --frozen-lockfile
```

Ready when: the install ends without errors.

## Preconditions

- None. This ticket has no visible surface yet; its behaviour is checked through the test suite.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` | Exit code 0 |
| 2 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; passing tests whose titles contain `text selection`, among them one for the Document (block `tests-pending-at-discharge-b8` or a block id), one for the Editor, one for a collapsed selection, one for a range outside one block's prose, one for the Assistant disabled, and one for the 500-character cut |
| 3 | `grep -rn "excerpt" apps/web/src/pages/analyses/*.ts apps/web/src/pages/analyses/*.tsx apps/web/src/shell/*.ts | grep -i "log"` | No line (the excerpt is never logged) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
