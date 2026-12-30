# Validation 01 · Boards for the menu, the two pages and the context bubble

Feature: `library-split-and-assistant-focus` · Epic: `01-design` · Ticket: `01-boards`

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
| 1 | Run `python3 /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/mockups/check_dc.py /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/mockups/conversation-first` | It ends without errors |
| 2 | Run `grep -l '>[^<]*Library' /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/mockups/conversation-first/project/*.dc.html` | Prints nothing |
| 3 | Run `ls /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/mockups/conversation-first/project/ | grep -c '^Analyses'` and the same for `^Reports-Of-One-Analysis` | At least 7, and 1 |
| 4 | Run `grep -o 'nav-item__label">[^<]*' /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/mockups/conversation-first/project/Analyses.dc.html` | In order: Search, Playbooks, Reports, Analyses, Tasks, then Data, Admin (and the collapse item) |
| 5 | Run `grep -c 'On Tests pending at discharge' /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/mockups/conversation-first/project/Artifact-Open.dc.html` | At least 1 |
| 6 | Run `grep -c 'On the conversation' /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/mockups/conversation-first/project/Main.dc.html` | 0 (Start has no bubble) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
