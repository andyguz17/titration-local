# Validation 01 · The question box in `@helios/ui`

Feature: `assistant-question-box` · Epic: `01-question-box` · Ticket: `01-box-component`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-question-box.
```

Ready when: `pnpm --version` prints a version in that folder.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` | Exit code 0 |
| 2 | `pnpm --filter @helios/ui test` | Exit code 0, no failed test |
| 3 | `pnpm --filter @helios/ui exec storybook build --quiet -o storybook-static-validation` | Exit code 0 |
| 4 | `grep -o '"title":"[^"]*[Qq]uestion[^"]*"' packages/ui/storybook-static-validation/index.json \| sort -u` | At least one story group for the question box |
| 5 | `grep -o -i -E '"name":"[^"]*(P9\|C27\|C28\|A25\|P11\|R5)[^"]*"' packages/ui/storybook-static-validation/index.json \| sort -u \| wc -l` | 6 or more (one story per board) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -rf packages/ui/storybook-static-validation
```
