# Validation 02 · The block for a choice with something on the page

Feature: `assistant-options-non-chart` · Epic: `03-already-on-the-page` · Ticket: `02-ui-foot-and-buttons`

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
| 1 | Run `pnpm --filter @helios/ui test -- options` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart | exit code 0 and the output lists at least one passed test whose name contains "on the page" and one whose name contains "leaves the page" |
| 2 | Run `pnpm --filter @helios/ui check` | exit code 0 |
| 3 | `grep -rn "the page is unchanged until you choose" packages/ui/src/components/options/ --include=*.tsx -l` | lists at least one component file |
| 4 | `grep -rn "On the page today" packages/ui/src/components/options/ --include=*.stories.tsx -l` | prints nothing or a stories file; and `grep -rn "onPage" packages/ui/src/components/options/ --include=*.stories.tsx -l` lists the stories file |
| 5 | `grep -rnil 'filter' packages/ui/src/components/options/ --include=*.tsx --exclude=*.stories.tsx --exclude=*.test.tsx` | prints nothing |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
