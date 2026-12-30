# Validation 03 · Places in the answer

Feature: `assistant-never-invent` · Epic: `01-where-i-looked` · Ticket: `03-places-in-the-answer`

The validator runs exactly these steps and nothing else. It never opens source code, never investigates a failure and never judges what the Assistant says. The Assistant is not deterministic: the browser steps only run when the Assistant itself gave a list.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `GET http://localhost:5774` answers 200 and `GET http://localhost:3600/health` answers 200.

## Preconditions

- The sample data is loaded and `GET http://localhost:5762/health` answers 200.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline, in `/home/andres/Helios/titration/.claude/worktrees/assistant-never-invent`: `pnpm --filter @titration/web test -- AssistantAnswerView assistant` | Exit 0; a test renders a turn with places and one without |
| 2 | Open `http://localhost:5774`, start a new Conversation and send "Which collectors have the most contaminated blood cultures?" Wait for the answer | An answer appears and the turn ends |
| 3 | If the answer has a list labelled "Where I looked:", note the number of rows | Each row shows a name and a smaller line; the list is under the answer text. If there is no list, send the same question once more, up to 3 times in total; with no list after 3, report `INCONCLUSIVE: no list given` and stop (not a failure of the product) |
| 4 | Reload the page and open the same Conversation | The same rows show under the same answer |
| 5 | In a new Conversation send "How many patients are there?" | The answer carries no "Where I looked:" list |

## Pass

Step 1 matched; steps 2 to 5 matched, or step 3 was INCONCLUSIVE and the step 1 tests pass.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Delete the Conversations created above from the Conversations page, if the product offers it; otherwise nothing.
