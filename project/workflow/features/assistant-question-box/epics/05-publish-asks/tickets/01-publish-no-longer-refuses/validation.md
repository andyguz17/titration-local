# Validation 01 · Publish no longer refuses for what the Assistant can settle or ask

Feature: `assistant-question-box` · Epic: `05-publish-asks` · Ticket: `01-publish-no-longer-refuses`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:6074 answers 200 and GET http://localhost:6062/health answers 200.

## Preconditions

- Playbook A: in the web, New playbook, send "I want a playbook about the lab tests that are still pending when patients leave", wait until the turn ends and the studio shows one analysis. Give it a name no other playbook has by double click on the name: "Validation 05-01 A".
- Playbook B: in the web, New playbook, send nothing. It has no analysis.
- Note the draft id of each from the browser's network requests to `http://localhost:6062/playbook-drafts`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In the browser's network log, or with the same headers the web sends, `POST http://localhost:6062/playbook-drafts/<B>/publish` | 409 and the body's code is `no_analysis` |
| 2 | `GET http://localhost:6062/playbook-drafts/<A>` (the read the web makes when the studio opens) | 200; the body carries what is open for publishing as a list or counts, and no field or check named `no_guide`, `no_purpose`, `no_questions`, `open_questions` or `piece_does_not_run` |
| 3 | `POST http://localhost:6062/playbook-drafts/<A>/publish` with the body the web sends for "Publish as it is" (keeping assumptions) | 200 or 201; the body says it is published with version 1.0.0. It is not a 409 |
| 4 | `GET http://localhost:6062/playbook-drafts/<A>` | 200; it is published at version 1.0.0; any assumption listed as open in step 2 is still listed as open |
| 5 | `POST http://localhost:6062/playbook-drafts/<A>/publish` again | 409 with `nothing_to_publish` or `version_already_published` |
| 6 | Open http://localhost:6074, Playbooks | "Validation 05-01 A" is listed as installed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
In the web: discard playbook B with the bin of its header. Leave "Validation 05-01 A" published.
```
