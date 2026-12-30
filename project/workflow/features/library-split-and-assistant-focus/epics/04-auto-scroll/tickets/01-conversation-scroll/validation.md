# Validation 01 · Question-to-top as the only conversation scroll

Feature: `library-split-and-assistant-focus` · Epic: `04-auto-scroll` · Ticket: `01-conversation-scroll`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- A conversation with at least one earlier answer longer than the window (ask the Assistant for a detailed explanation).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In that conversation send "Explain in detail how the pending rate is calculated, step by step" | The question moves to the top of the column; the answer starts right under it and stays in view from its first line while it grows |
| 2 | When the answer ends | The column did not jump to the end |
| 3 | Send another long question and, while it answers, scroll up with the wheel | The view stays where you scrolled |
| 4 | Open Conversations and open that conversation again | It shows the end of the last answer |
| 5 | Run `grep -rn 'question_scroll\|useFollowEnd' /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/apps/web/src /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/apps/web/README.md` | Prints nothing |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
