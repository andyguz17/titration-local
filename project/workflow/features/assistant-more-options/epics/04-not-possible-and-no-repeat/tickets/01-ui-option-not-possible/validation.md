# Validation 01 · The option that is not possible

Feature: `assistant-more-options` · Epic: `04-not-possible-and-no-repeat` · Ticket: `01-ui-option-not-possible`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/assistant-more-options status` answers.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `pnpm --filter @helios/ui test -- options` in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options | exit code 0 and the output lists at least one passed test whose name contains "not possible" |
| 2 | Run `pnpm --filter @helios/ui check` in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options | exit code 0 |
| 3 | `grep -rn "Not possible with your data" packages/ui/src/components/options/ --include=*.tsx -l` | lists at least one component file and one stories file |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
