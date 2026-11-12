# Validation 02 · Sample instructions and roadmap

Feature: `assistant-context-and-tools` · Epic: `03-run-result-sample` · Ticket: `02-sample-instructions-and-roadmap`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: http://localhost:5374 answers 200 and `curl -s -o /dev/null -w "%{http_code}" http://localhost:3200/health` prints 200.

## Preconditions

- http://localhost:5374/analyses lists at least one analysis with query blocks. Open it (its Editor) and find the first block whose result is a table with between 3 and 30 rows; call its number N. If no block shows a result yet, click "Run analysis" and wait. If no block in any analysis has that many rows (the seeded ones give 0 or 100): open the analysis "pending-by-weekday" (http://localhost:5374/analyses/pending-by-weekday?segment=blocks), ask the Assistant "Change block 1 so it returns only its first 5 rows, then run it", accept the proposed change (Accept or Approve plan), wait until the turn ends and block 1 shows 5 rows; N is 1. Use a new Conversation for the steps.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Select block N and note the values of one numeric column from the table on the page | At least three values noted |
| 2 | Open the Assistant dock, start a new Conversation, send "Run block N and tell me what it shows" and wait for the answer (at most 3 minutes) | The answer quotes at least two of the noted values and says how they move (up, down, stable or similar); it does not tell the person to read the values in the Editor |
| 3 | `grep -rniE "only (the )?row count" /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/services/assistant/.agent` | No line |
| 4 | `grep -rnil "truncated" /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/services/assistant/.agent` | At least `agents/assistant.md` and `skills/product/tool-choice/SKILL.md` |
| 5 | `wc -l` on every `SKILL.md` under `/home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/services/assistant/.agent/skills` | None above 150 lines |
| 6 | `grep -n "#43" /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/ROADMAP.md` and `grep -n "#42" ` on the same file | #42 is still on a line under "Decided fixes to what is shipped"; #43 is not on a line that reads as work still to do in that section |
| 7 | In `/home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools` run `pnpm --filter @titration/assistant test` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
