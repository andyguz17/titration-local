# Validation 02 · Design documents: product map, briefs, ADR and pending rows

Feature: `library-split-and-assistant-focus` · Epic: `01-design` · Ticket: `02-docs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus branch --show-current` prints `feat/library-split-and-assistant-focus`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `grep -n 'Reports, Analyses, Tasks' /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/decisions/0013-web-app-architecture.md` | At least one line |
| 2 | Run `grep -n '^| 117 \|^| 245 ' /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/05-pending.md` | Both rows say closed and name `library-split-and-assistant-focus` |
| 3 | Run `grep -c 'Save to Library' /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/00-product-map.md` | 0 |
| 4 | For each board named in the boards table of `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/modules/11-library/brief.md`, check `ls /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/mockups/conversation-first/project/<name>` | Every file exists |
| 5 | Run `grep -n '2026-12-21' /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/modules/01-conversation/brief.md` | A Decision log row names the context bubble and the scrolling rules |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
