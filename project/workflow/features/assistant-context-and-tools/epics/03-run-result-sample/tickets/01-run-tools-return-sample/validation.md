# Validation 01 · Run tools return a sample

Feature: `assistant-context-and-tools` · Epic: `03-run-result-sample` · Ticket: `01-run-tools-return-sample`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: http://localhost:5374 answers 200 and `curl -s -o /dev/null -w "%{http_code}" http://localhost:3200/health` prints 200.

## Preconditions

- http://localhost:5374/analyses lists at least one analysis with query blocks. Open it (its Editor) and find the first block whose result is a table with between 2 and 30 rows; call its number N. If no block shows a result yet, click "Run analysis" and wait until the blocks show results. If no block in any analysis has that many rows (the seeded ones give 0 or 100): open the analysis "pending-by-weekday" (http://localhost:5374/analyses/pending-by-weekday?segment=blocks), ask the Assistant "Change block 1 so it returns only its first 5 rows, then run it", accept the proposed change (Accept or Approve plan), wait until the turn ends and block 1 shows 5 rows; N is 1. Use a new Conversation for the steps.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Select block N and note the column names and the values of its first two rows from the table on the page | Column names and at least two numeric or text values noted |
| 2 | Open the Assistant dock, start a new Conversation, send "Run block N and tell me what it shows" (with the number) and wait for the answer (at most 3 minutes) | A step line reads "Ran block N · R rows", R being the row count of the table (the wording on main, unchanged) |
| 3 | Read the answer | It contains at least two of the values noted in step 1 (same numbers, rounding allowed) and does not say that it only received the row count |
| 4 | Look at block N's table on the page again | Same columns and rows as in step 1; nothing new on the page mentions a sample or a limit |
| 5 | In `/home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools` run `pnpm --filter @titration/web test` | Exit code 0 |
| 6 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/assistant test` (same folder) | Both exit code 0 |
| 7 | `grep -niE "sample" /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/apps/web/README.md` | At least one line in the Client tools section |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
