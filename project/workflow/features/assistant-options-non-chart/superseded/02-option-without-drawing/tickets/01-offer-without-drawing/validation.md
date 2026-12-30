# Validation 01 · Offer an option with nothing to draw

Feature: `assistant-options-non-chart` · Epic: `02-option-without-drawing` · Ticket: `01-offer-without-drawing`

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
| 1 | Run `pnpm --filter @titration/assistant test -- offer-options` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart | exit code 0 and the output lists at least one passed test whose name contains "not drawn" |
| 2 | Run `pnpm --filter @titration/assistant test -- offer-check offer-repeats resume-turn` | exit code 0 |
| 3 | Run `pnpm --filter @titration/assistant check` | exit code 0 |
| 4 | `grep -c 'not drawn' docs/decisions/0045-assistant-offers-options-inside-the-analysis.md` | 1 or more |
| 5 | `grep -rnil 'filter' services/assistant/src/conversation/tools/offer-options.ts` | prints nothing |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
