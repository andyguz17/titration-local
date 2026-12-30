# Validation 01 · The block of options and one option in `@helios/ui`

Feature: `assistant-options` · Epic: `03-options-in-the-page` · Ticket: `01-ui-option-parts`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-options.
```

Ready when: the commands run.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && source /home/andres/Helios/titration/.claude/toolchain/env.sh && pnpm --filter @helios/ui check` | exit code 0 |
| 2 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && source /home/andres/Helios/titration/.claude/toolchain/env.sh && pnpm --filter @helios/ui test` | 0 failed |
| 3 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -rl 'Add the chosen' packages/ui/src \| wc -l` and `grep -rl 'not in the analysis yet' packages/ui/src \| wc -l` | each 1 or more |
| 4 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -c 'Add the\|OptionsOffer\|not in the analysis yet' packages/ui/schemas/page-scope.v1.json` | `0` |
| 5 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && git diff origin/main --stat -- packages/ui/schemas/page-scope.v1.json \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
