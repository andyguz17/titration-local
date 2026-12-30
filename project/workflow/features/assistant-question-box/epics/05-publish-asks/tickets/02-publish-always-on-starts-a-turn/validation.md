# Validation 02 · Publish is always on and starts a turn of the Assistant

Feature: `assistant-question-box` · Epic: `05-publish-asks` · Ticket: `02-publish-always-on-starts-a-turn`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:6074 answers 200 and the Start page shows the composer.

## Preconditions

- Playbook A: New playbook, send "I want a playbook about the lab tests that are still pending when patients leave", wait until the turn ends and the studio shows one analysis. Rename it by double click to "Validation 05-02 A <HHMM>" (HHMM = the current time, so the name is not taken by an earlier run; check the title changed before going on).
- Playbook B: New playbook, send nothing.

The Assistant decides whether it asks before publishing. Steps 5 to 7 name both outcomes; follow the one that happens.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open playbook B and look at Publish | It cannot be pressed |
| 2 | Open playbook A, open Details | No text starting with "Publish is off" is on the page |
| 3 | Look at Publish in the header of A; hover it | It can be pressed; it shows no note or tooltip about being off |
| 4 | Press Publish, with the network log open | The conversation shows the tag "You chose Publish" exactly once on the person's side; the Assistant starts working; no request to `http://localhost:6062/playbook-drafts/<id>/publish` was sent by the page at the moment of the press |
| 5 | Wait until the Assistant stops | One of two: (a) a box titled "Before I publish" with the tag "Needs your answer" is in the conversation; (b) the turn ended and the playbook is published. In (b) go to step 8 |
| 6 | (a) Look at the header, then reload the page | Where Publish was, the header reads "Publishing · waiting for N answers" (or "waiting for 1 answer"), with N the number of questions the box's head counts (1 when it shows no "of"); after the reload the box and the header read the same |
| 7 | (a) Choose "Publish as it is" in the foot of the box and wait until the turn ends | The box is gone; the playbook is published |
| 8 | Look at the end of the turn in the conversation | One list of what changed; its last line reads "Published for " followed by the Organization's name and " and installed · version 1.0.0" |
| 9 | Look at the header and the version line | Subtitle "Playbook · version 1.0.0 · published for " and the Organization's name; the button reads "Published" and cannot be pressed; the version line shows "Version 1.0.0", "People get this version" and the publish date with a time (e.g. "First published · Today 22:25") |
| 10 | Look under the composer | "Published. A change you ask for now makes the next version, not published until you choose Publish." |
| 11 | Open Playbooks | "Validation 05-02 A <HHMM>" is listed as installed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
In the web: discard playbook B with the bin of its header. Leave "Validation 05-02 A <HHMM>" published.
```
