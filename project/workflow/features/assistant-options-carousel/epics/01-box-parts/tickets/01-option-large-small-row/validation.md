# Validation 01 · The large option, the small drawing and the row

Feature: `assistant-options-carousel` · Epic: `01-box-parts` · Ticket: `01-option-large-small-row`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel.
```

Ready when: the folder exists and `node_modules` is in it.

## Preconditions

- None.

## Steps

In the table `\|` stands for the character `|`.

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui exec vitest run src/components/options --reporter=verbose` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel | exit code 0; the output names tests about the eye ("See it full size"), the small drawing and the row |
| 2 | `grep -rn "See it full size" /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel/packages/ui/src/components/options --include=*.tsx -l` | at least `option-choice.tsx` is listed |
| 3 | `grep -rln "Not possible: " /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel/packages/ui/src/components/options` | at least one file that is not a test or a story |
| 4 | `ls /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel/packages/ui/src/components/options/*.stories.tsx` | at least two story files, and none of them is the only one that mentions the large option |
| 5 | `pnpm --filter @helios/ui check` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel | exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
