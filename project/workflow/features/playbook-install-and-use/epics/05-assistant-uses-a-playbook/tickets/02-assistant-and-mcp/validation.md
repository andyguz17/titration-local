# Validation 02 · The Assistant is told which playbooks are installed

Feature: `playbook-install-and-use` · Epic: `05-assistant-uses-a-playbook` · Ticket: `02-assistant-and-mcp`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Run alone: the orchestrator runs the validations that install a sample one at a time.

This validation uses the model. The Assistant decides by itself how to answer; no step checks the wording of its sentences, only the origin line of the analysis (written by Titration) and stored fields. When the Assistant ends a turn in text without opening an analysis, the block of steps it belongs to (8 to 12, or 15 to 20) may be repeated once, from its first step, in a new Conversation; a second answer without an analysis is a fail.

Waiting is always "wait until the page shows X", for as long as the Assistant is still working (the Conversation shows it thinking or working); no number of seconds is a pass condition.

Every request to titration carries the header `X-Organization-Id: northgate-health`. `PB` stands for `example-lab-reports-by-status`. Files under `services/assistant/.agent/` are knowledge files the validator is told to read here, in the worktree `/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use`.

Ready when: `GET http://localhost:5474` answers 200 and `GET http://localhost:5462/playbooks` answers 200.

## Preconditions

- The local catalog holds `example-lab-reports-by-status` with every requirement met (the stack loads the samples folder). The steps install and remove it themselves.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Search `services/assistant/.agent/skills/product/analysis-page/SKILL.md` for `until playbooks exist` | No match |
| 2 | Search the same file for `titration_read_playbook` | At least one match |
| 3 | Search `services/assistant/.agent/agents/assistant.md` for the line starting `discover:` | It reads `discover: ["*"]` |
| 4 | Search every file under `services/assistant/.agent/` for `example-lab-reports-by-status` and for `/playbooks` | No match for either |
| 5 | `DELETE http://localhost:5462/playbooks/PB/install` | 204 |
| 6 | `GET http://localhost:5462/playbooks/PB` | 200; note `name` as N, `version` as V and the first entry of `questions` as Q |
| 7 | `POST http://localhost:5462/playbooks/PB/install` | 200 |
| 8 | In the browser, open `http://localhost:5474/` | Start shows a text box with the placeholder "Ask about your lab, or say what you want to make" |
| 9 | Type Q into that text box | The box holds Q |
| 10 | Press Enter | The address becomes `/conversations/<id>` and the Conversation shows Q as the person's message. Note the id as C1 |
| 11 | Wait until the region named "Analysis" shows a header with a line starting "Analysis ·" | The line reads "Analysis · draft, not saved yet · from the playbook N" (N from step 6) |
| 12 | `GET http://localhost:5462/analyses?conversationId=C1` | 200; one analysis whose `origin.kind` is `playbook`, `origin.name` is N and `origin.version` is V |
| 13 | `DELETE http://localhost:5462/playbooks/PB/install` | 204 |
| 14 | `GET http://localhost:5462/playbooks/installed` | 200; no entry has `id` `example-lab-reports-by-status` |
| 15 | In the browser, open `http://localhost:5474/` | Start shows the same text box |
| 16 | Type Q into the text box | The box holds Q |
| 17 | Press Enter | The address becomes `/conversations/<id>` with an id other than C1. Note it as C2 |
| 18 | Wait until the region named "Analysis" shows a header with a line starting "Analysis ·" | The line reads "Analysis · draft, not saved yet · made by the Assistant, no playbook" |
| 19 | Wait until the Conversation no longer shows the Assistant working (the message box accepts a new message) | The turn has ended |
| 20 | Evaluate once in the page: `document.querySelectorAll('[aria-label="Conversation"] a[href*="/playbooks"]').length` | 0 |
| 21 | `GET http://localhost:5462/analyses?conversationId=C2` | 200; every analysis listed has `origin.kind` `assistant` and `origin.name` null |
| 22 | In the browser, open `http://localhost:5474/conversations/C1` | The Conversation of step 10 opens |
| 23 | `GET http://localhost:5462/analyses?conversationId=C1` | 200; the analysis of step 12 is still listed with `origin.kind` `playbook` and `origin.name` N |

Acceptance covered: 6 (steps 1, 2, 4), 7 (3, and 11 shows the tools reached the model), 8 (5 to 21), the kept origin after Remove (22, 23). Acceptance 1 to 5 are the service's own tests (the context line, the fallback, the single read, the unchanged system prompt); they are not observable from outside the service and have no step here.

## Pass

Every step's "Expect" matched (with at most one repeat of each block as Setup allows).

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. For step 11 or 18, say whether the Assistant ended without an analysis on both tries or the origin line read something else.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Replace C1 and C2, and any Conversation a repeat created.

```sh
curl -s -X DELETE -H "X-Organization-Id: northgate-health" http://localhost:5462/playbooks/example-lab-reports-by-status/install
curl -s -X POST -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"ids":["C1","C2"]}' http://localhost:3300/conversations/delete
curl -s -X POST -H "X-Organization-Id: northgate-health" -H "Content-Type: application/json" -d '{"conversationIds":["C1","C2"]}' http://localhost:5462/analyses/pages/delete-by-conversation
```
