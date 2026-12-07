# Validation 01 · Titration hands a playbook to the Assistant

Feature: `playbook-install-and-use` · Epic: `05-assistant-uses-a-playbook` · Ticket: `01-titration-playbook-for-the-assistant`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300, mcp http://localhost:5460.
```

Run alone: the orchestrator runs the validations that install a sample one at a time.

No step uses the model. Every request to titration carries the header `X-Organization-Id: northgate-health` unless the step says otherwise; requests with a body also carry `Content-Type: application/json`. `PB` stands for `example-lab-reports-by-status`.

A person can create a page analysis over HTTP for the local Organization: `POST /analyses/pages` needs only that header and any non-empty `conversationId`. The steps use the Conversation ids `validation-05-01-a` and `validation-05-01-b`, which no real Conversation has.

Ready when: `GET http://localhost:5462/playbooks` answers 200.

## Preconditions

- The local catalog holds `example-lab-reports-by-status` with every requirement met (the stack loads the samples folder). Nothing else to create: the steps install and remove it themselves.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `DELETE http://localhost:5462/playbooks/PB/install` | 204 |
| 2 | `GET http://localhost:5462/playbooks/installed` | 200; no entry of `playbooks` has `id` `example-lab-reports-by-status` |
| 3 | `GET http://localhost:5462/playbooks/PB/guide` | 404; the body's code is `playbook-not-installed` |
| 4 | `GET http://localhost:5462/playbooks/does-not-exist/guide` | 404 |
| 5 | `POST http://localhost:5462/analyses/pages` with `{"title":"Validation 05-01 refused","conversationId":"validation-05-01-a","origin":{"kind":"playbook","playbook":"example-lab-reports-by-status","analysis":"anything"}}` | 409; the body's code is `playbook-not-installed` |
| 6 | `GET http://localhost:5462/analyses?conversationId=validation-05-01-a` | 200; the list is empty |
| 7 | `GET http://localhost:5462/playbooks/PB` | 200; note `name` as N and `version` as V |
| 8 | `POST http://localhost:5462/playbooks/PB/install` | 200 |
| 9 | `GET http://localhost:5462/playbooks/installed` | 200; one entry has `id` `example-lab-reports-by-status`, `name` equal to N, `version` equal to V and a non-empty text in `whenToUse` |
| 10 | `GET http://localhost:5462/playbooks/PB/guide` | 200; `id` is `example-lab-reports-by-status`, `name` is N, `version` is V, `guide` is a non-empty text, `workingNotes` is present, `analyses` has at least one entry with `name`, `title` and `summary`. Note the first entry's `name` as A |
| 11 | `POST http://localhost:5462/analyses/pages` with `{"title":"Validation 05-01 copy","conversationId":"validation-05-01-b","origin":{"kind":"playbook","playbook":"example-lab-reports-by-status","analysis":"A"}}` (A from step 10) | 201; `origin.kind` is `playbook`, `origin.name` is N, `origin.version` is V, `page` is not null, `calculations` has at least one entry. Note `id` as X and the number of calculations as C |
| 12 | `GET http://localhost:5462/analyses/X` | 200; the same `origin` as step 11, `page` not null, C calculations |
| 13 | `POST http://localhost:5462/analyses/pages` with `{"title":"Validation 05-01 typed","conversationId":"validation-05-01-a","origin":{"kind":"playbook","name":"Anything"}}` | 400; the body's code is `invalid_body` |
| 14 | `POST http://localhost:5462/analyses/pages` with `{"title":"Validation 05-01 unknown","conversationId":"validation-05-01-a","origin":{"kind":"playbook","playbook":"example-lab-reports-by-status","analysis":"no-such-analysis"}}` | 400; the body's code is `invalid_body` |
| 15 | `POST http://localhost:5462/analyses/pages` with `{"title":"Validation 05-01 assistant","conversationId":"validation-05-01-a","origin":{"kind":"assistant"}}` | 201; `origin.kind` is `assistant`, `origin.name` and `origin.version` are null, `page` is null. Note `id` as Y |
| 16 | `GET http://localhost:5462/analyses?conversationId=validation-05-01-a` | 200; exactly one analysis, with `id` Y (steps 5, 13 and 14 created nothing) |
| 17 | `GET http://localhost:5462/playbooks/installed` without the header `X-Organization-Id` | 400 |
| 18 | `GET http://localhost:5462/openapi/v1.json` | 200; the text holds `/playbooks/installed` and `/playbooks/{id}/guide` |
| 19 | `npx -y @modelcontextprotocol/inspector --cli http://localhost:5460/mcp --transport http --method tools/list` | The output lists a tool named `titration_read_playbook` |
| 20 | `npx -y @modelcontextprotocol/inspector --cli http://localhost:5460/mcp --transport http --header "X-Organization-Id: northgate-health" --method tools/call --tool-name titration_read_playbook --tool-arg <its one parameter, named as step 19 printed it>=example-lab-reports-by-status` | The result is not an error and holds the text of `guide` read in step 10 (compare its first line) |
| 21 | `DELETE http://localhost:5462/playbooks/PB/install` | 204 |
| 22 | `GET http://localhost:5462/playbooks/PB/guide` | 404 |
| 23 | `GET http://localhost:5462/playbooks/installed` | 200; no entry has `id` `example-lab-reports-by-status` |
| 24 | `GET http://localhost:5462/analyses/X` | 200; `origin.kind` is `playbook`, `origin.name` is N, `origin.version` is V, `page` not null, C calculations |
| 25 | The command of step 20 again | The result is not a tool failure and says the playbook is not installed; it holds no Guide text |

Acceptance covered: 1 (steps 2, 9, 23), 2 (3, 4, 10, 22), 3 (11, 12), 4 (5, 6), 5 (13, 16), 6 (14, 16), 7 (21, 24), 8 (15), 9 (18), 10 (19, 20, 25), 11 (17; the stack holds one Organization, so isolation between two is covered by the ticket's tests, not here).

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE -H "X-Organization-Id: northgate-health" http://localhost:5462/playbooks/example-lab-reports-by-status/install
curl -s -X POST -H "X-Organization-Id: northgate-health" -H "Content-Type: application/json" -d '{"conversationIds":["validation-05-01-a","validation-05-01-b"]}' http://localhost:5462/analyses/pages/delete-by-conversation
```
