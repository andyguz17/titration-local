# Validation 01 · The tag and the list, as components

Feature: `analysis-preview-in-conversation` · Epic: `01-what-you-did-and-what-changed` · Ticket: `01-tag-and-list`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-preview-in-conversation.
```

Ready when: `ls package.json` prints the name.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` | exit 0 |
| 2 | `pnpm --filter @helios/ui test` | exit 0, no failed test |
| 3 | `grep -rl 'You chose Publish' packages/ui/src --include=*.stories.tsx \| wc -l` (type a plain pipe) | `1` or more |
| 4 | `grep -rl 'What changed' packages/ui/src \| wc -l` (type a plain pipe) | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
