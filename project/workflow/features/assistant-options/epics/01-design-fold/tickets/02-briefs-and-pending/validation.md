# Validation 02 · Briefs, registry, pending row and pictures

Feature: `assistant-options` · Epic: `01-design-fold` · Ticket: `02-briefs-and-pending`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-options.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/assistant-options status` answers.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -c 'Add the 1 chosen' docs/modules/02-analysis/assistant-options/brief.md && grep -c 'Add the chosen' docs/modules/02-analysis/assistant-options/brief.md && grep -c 'Cancel' docs/modules/02-analysis/assistant-options/brief.md` | three numbers, each 1 or more |
| 2 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && ls docs/modules/02-analysis/assistant-options/reference/Options.png docs/modules/02-analysis/assistant-options/reference/Options-Chosen.png docs/modules/02-analysis/assistant-options/reference/Options-Cancelled.png \| wc -l` | `3` |
| 3 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -c 'reference/Options-Chosen.png\|reference/Options-Cancelled.png' docs/modules/02-analysis/assistant-options/brief.md` | 2 or more |
| 4 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -c '2026-12-14' docs/design/modules/02-analysis/brief.md && grep -c '2026-12-14' docs/design/03-artifacts.md` | two numbers, each 1 or more |
| 5 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && tail -1 docs/design/05-pending.md \| cut -c1-8` | `\| 326 \|` |
| 6 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -n 'Status: planned (feat/assistant-options)' docs/modules/02-analysis/assistant-options/brief.md \| wc -l` | `1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
