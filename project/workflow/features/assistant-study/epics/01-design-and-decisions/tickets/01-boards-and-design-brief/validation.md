# Validation 01 · The Study boards and the design brief

Feature: `assistant-study` · Epic: `01-design-and-decisions` · Ticket: `01-boards-and-design-brief`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-study.
```

Ready when: the worktree exists

## Preconditions

- none

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls docs/design/mockups/conversation-first/project/ | grep -c "^Study"` | 7 |
| 2 | `grep -c "Study" docs/design/mockups/conversation-first/project/canvas.json` | 7 or more |
| 3 | `grep -ciE "\\b(turns?|cycles?|traces?)\\b" docs/design/mockups/conversation-first/project/Study.dc.html` | 0 |
| 4 | `grep -c "Guessed a column\|No answer\|Slow\|Asked again\|Context wasted\|Cache lost" docs/design/modules/13-study/brief.md` | 6 or more |
| 5 | `grep -c "13-study\|Study" docs/design/00-product-map.md` | 1 or more |
| 6 | `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first 2>&1 | grep -c "Study"` | 7 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
