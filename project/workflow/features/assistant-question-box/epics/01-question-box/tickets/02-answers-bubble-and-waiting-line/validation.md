# Validation 02 · The bubble of answers, the tag and the waiting sentence

Feature: `assistant-question-box` · Epic: `01-question-box` · Ticket: `02-answers-bubble-and-waiting-line`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:6074 answers 200.

## Preconditions

- Steps 1 and 2 need no server; run them in /home/andres/Helios/titration/.claude/worktrees/assistant-question-box.
- For step 3 on: a playbook draft that asks at Publish. Create it in the web: start a new conversation, ask "How many lab tests are still pending when patients leave? Decide yourself what counts as pending.", wait for the analysis, choose "Save as playbook", wait until the Assistant has finished its turn.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` | Exit code 0 |
| 2 | `pnpm --filter @helios/ui test` | Exit code 0, no failed test |
| 3 | In the playbook of the preconditions choose "Publish" | A box with the tag "Needs your answer" appears in the conversation. If the playbook is published with no box, ask in the composer "Add an analysis of time to result; choose yourself how to treat panels", wait, and choose Publish again |
| 4 | Read the line under the composer | "The Assistant is waiting for your answer above · 1 of N" when the head of the box says "1 of N"; "The Assistant is waiting for your answer above" with no count when the head has no count |
| 5 | Go through every question with the button of the foot, without changing a pick, and choose the last button | The box is gone. One message on the person's side holds, for each question, a line in small type and an answer under it; with more than one pair a hairline separates them |
| 6 | Reload the page | The same message with the same pairs is still there; no box is shown for those questions |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
In the web: Playbooks, uninstall and delete the playbook made here; delete the conversation used.
```
