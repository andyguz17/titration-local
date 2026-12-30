# Validation 03 · The Assistant's guideline for the Publish turn

Feature: `assistant-question-box` · Epic: `05-publish-asks` · Ticket: `03-publish-turn-guideline`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:6074 answers 200 and the Start page shows the composer.

## Preconditions

- Playbook A: New playbook, send "I want a playbook about the lab tests that are still pending when patients leave. Decide yourself whether cancelled orders count.", wait until the turn ends and the studio shows one analysis. Rename it by double click to "Validation 05-03 A <HHMM>" (HHMM = the current time, so the name is not already installed from an earlier run).
- Playbook B: the same, renamed "Validation 05-03 B <HHMM>".

The Assistant decides what it assumed and whether it asks. Never judge its sentences. Where a step names two outcomes, follow the one that happens; both pass.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open playbook A and press Publish; wait until the Assistant stops | "You chose Publish" shows once. One of two: (a) a box is in the conversation; (b) the turn ended with the line "Published for <Organization> and installed · version 1.0.0". Nothing says Publish was refused. In (b) go to step 7 |
| 2 | (a) Read the head and the foot of the box | Title "Before I publish"; tag "Needs your answer"; foot sentence "Your answers become rules in the Guide."; the foot has "Publish as it is" and one primary button |
| 3 | (a) Read the body | One question in view with a smaller line under it; at least two answer rows; the last row is the field "Something else…"; at most one row carries "Assumed", and a row that carries it is already picked. The words "Guide" and "assumption" do not appear in the question |
| 4 | (a) Look at the composer | Placeholder "Answer here, or pick an answer above"; under it "The Assistant is waiting for your answer above", followed by " · 1 of N" only when the head says "1 of N" |
| 5 | (a) Answer every question: on each, pick a row that does not carry "Assumed" when there is one, then the foot's button, until the last button | After the last button the box is gone; one bubble on the person's side lists each question with the answer picked; no box or card asks to approve a Plan |
| 6 | (a) Wait until the turn ends | The turn's list of what changed is one list; its last line reads "Published for <Organization> and installed · version 1.0.0" |
| 7 | Look at the header of A | The button reads "Published" and cannot be pressed |
| 8 | Open playbook B and press Publish; wait until the Assistant stops | The same two outcomes as step 1. In (b) go to step 10 |
| 9 | (a) Without picking anything, choose "Publish as it is" | The box is gone with no further question; the turn ends with "Published for <Organization> and installed · version 1.0.0" |
| 10 | Look at the header of B, then open Playbooks | The button reads "Published"; "Validation 05-03 A <HHMM>" and "Validation 05-03 B <HHMM>" are both listed as installed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (the two published playbooks stay)
```
