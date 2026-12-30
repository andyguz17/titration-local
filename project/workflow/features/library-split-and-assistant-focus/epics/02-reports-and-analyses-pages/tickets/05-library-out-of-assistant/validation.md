# Validation 05 · No Library in what the Assistant reads or says

Feature: `library-split-and-assistant-focus` · Epic: `02-reports-and-analyses-pages` · Ticket: `05-library-out-of-assistant`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:5262/health answers 200.

## Preconditions

- An analysis saved from a conversation (as in ticket 01).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `grep -rniw library /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/services/assistant/.agent /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/services/assistant/src/conversation/infrastructure/system-prompt.ts` | Prints nothing |
| 2 | Run `grep -rniw library /home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/services/mcp --include=*.cs | grep -i 'description'` | Prints nothing |
| 3 | In a new conversation at http://localhost:5274 ask: "Where can I find the analyses I saved?" | The answer names Analyses and does not contain the word Library |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

nothing
