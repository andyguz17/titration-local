# Validation 01 · The Study boards with what was made and used, and open flags

Feature: `study-resources` · Epic: `01-design-and-decisions` · Ticket: `01-study-boards`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/study-resources.
```

Ready when: the folder exists and `git -C /home/andres/Helios/titration/.claude/worktrees/study-resources status` answers.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cd docs/design/mockups/conversation-first && ls project/Study-Resource.dc.html project/Study-Conversation-Picked.dc.html project/Study-Conversation-Flagged.dc.html project/Study-Question-Flagging.dc.html` | the four files are listed |
| 2 | `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first | grep -i study` | one line per Study board, none with an error other than "has {{ holes" |
| 3 | `grep -c "What it made and used" docs/design/mockups/conversation-first/project/Study-Conversation.dc.html docs/design/mockups/conversation-first/project/Study.dc.html` | both counts are 1 or more |
| 4 | `grep -c "Show everything" docs/design/mockups/conversation-first/project/Study.dc.html` | 1 or more |
| 5 | `grep -c "Study-Resource" docs/design/mockups/conversation-first/project/canvas.json docs/design/modules/13-study/brief.md` | both counts are 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
