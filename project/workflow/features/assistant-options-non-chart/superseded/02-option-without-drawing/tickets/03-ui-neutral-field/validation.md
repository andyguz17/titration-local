# Validation 03 · The block's texts when nothing is drawn

Feature: `assistant-options-non-chart` · Epic: `02-option-without-drawing` · Ticket: `03-ui-neutral-field`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart status` answers.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `pnpm --filter @helios/ui test -- options` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart | exit code 0 and the output lists at least one passed test whose name contains "no drawing" |
| 2 | Run `pnpm --filter @helios/ui check` | exit code 0 |
| 3 | `grep -rn "Say what you want instead" packages/ui/src/components/options/ --include=*.tsx -l` | lists at least one component file |
| 4 | `grep -rnil 'filter' packages/ui/src/components/options/` | prints nothing |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
