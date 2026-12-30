# Validation 03 · `ask_person` carries the whole box

Feature: `assistant-question-box` · Epic: `01-question-box` · Ticket: `03-ask-tool-carries-the-box`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:3900/health answers 200.

## Preconditions

- Steps 1 to 3 need no server; run them in /home/andres/Helios/titration/.claude/worktrees/assistant-question-box.
- For step 4 on: a playbook draft that asks at Publish. Create it in the web: new conversation, ask "How many lab tests are still pending when patients leave? Decide yourself what counts as pending.", wait for the analysis, choose "Save as playbook", wait until the Assistant has finished.
- Steps 5 to 7 read what the web itself receives and sends: use the browser's network requests to http://localhost:3900 (the response of `GET /conversations/<id>` and the body of `POST /conversations/<id>/turns/<turnId>/resume`), not hand-made requests.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` | Exit code 0 |
| 2 | `pnpm --filter @titration/assistant test` | Exit code 0, no failed test |
| 3 | `grep -c "blockId" docs/decisions/0018-assistant-contract.md` | 0 |
| 4 | In the playbook of the preconditions choose "Publish" | A box is waiting in the conversation. If the playbook is published with no box, ask "Add an analysis of time to result; choose yourself how to treat panels", wait, choose Publish again |
| 5 | Reload the page and read the response of `GET http://localhost:3900/conversations/<id>`: its last turn | `status` is `waiting`; `waitingFor.kind` is `question`; it holds the title "Before I publish", a list of questions, each with a list of answers that each have an id and words; in each question exactly one answer is marked as assumed; a foot with a second action whose words are "Publish as it is" |
| 6 | Answer every question with the button of the foot and choose the last button; read the body of the `POST .../resume` request the web sent | One request; its body holds one answer per question of step 5, each naming an answer id seen in step 5; the response code is 2xx |
| 7 | When the Assistant has finished, reload and read the last turns in the response of `GET .../conversations/<id>` | No turn is `waiting`; the record of the asking step holds each question with the answer given |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
In the web: Playbooks, uninstall and delete the playbook made here; delete the conversation used.
```
