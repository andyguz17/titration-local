# Validation 04 · The box in the conversation

Feature: `assistant-question-box` · Epic: `01-question-box` · Ticket: `04-box-in-the-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:6074 answers 200 and the Start page shows the composer.

## Preconditions

- Playbook A, which asks at Publish with a box that has a foot. In the web: new conversation, ask "How many lab tests are still pending when patients leave, and how long do results take? Decide yourself what counts as pending and how to treat panels.", wait for the analysis, choose "Save as playbook", wait until the Assistant has finished. If Publish later publishes with no box, make the playbook again with a question that leaves the Assistant another choice of its own.
- Two saved analyses for one question, for the box without a foot. In the web: on Playbooks make sure a playbook is installed; in a new conversation ask one of its questions, wait, choose "Save to Library"; ask "Group it by service" and wait for the next version. In a second new conversation write "Start a new analysis from the playbook for: <the same question>", wait, ask "Show only weekends", and choose "Save to Library".
- The words of the Assistant differ on every run: check only the texts quoted here and the structure.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open playbook A and choose "Publish" | On the Assistant's side a box titled "Before I publish" with the tag "Needs your answer"; one question in view; one row already picked with "Assumed" at its right; a last row "Something else…"; a foot with "Your answers become rules in the Guide.", "Publish as it is" and "Next" (or, with one question only, a button that names the action) |
| 2 | Read the composer | Placeholder "Answer here, or pick an answer above"; under it "The Assistant is waiting for your answer above · 1 of N" where the head says "1 of N" (no count when the head has none) |
| 3 | If the head says "1 of N": pick a row that was not picked, choose "Next" | The next question shows; head and composer line say "2 of N"; the Assistant has not started working |
| 4 | Choose the "Previous question" arrow | The first question shows with the row picked in step 3 still marked and "Assumed" still on the row it was on |
| 5 | Reload the page | The box is still there, waiting, on its first question |
| 6 | On the first question type "Count them only when the order was placed in the last 24 hours" in "Something else…" and go on with the button; on each later question type "Use your assumption" in the composer and send it, until the box is gone | After each send but the last, the box showed the next question and the Assistant did not work. At the end the box is gone and one message on the person's side lists every question in small type with its answer; the first answer is the sentence typed, as written |
| 7 | Reload the page | The same message is there; no box for those questions |
| 8 | In a new conversation ask the question of the second precondition | A box titled "Which one do you want to work on?" with the tag "Needs your answer", one row per saved analysis, a row "New from the playbook" set apart, no foot and no "Something else…" row. Composer placeholder "Or say which one in your own words"; under it "The Assistant is waiting for your answer above" with no count |
| 9 | Pick the first row | The box is replaced by a message of the person with "Which one do you want to work on?" in small type and the name of that analysis under it; the Assistant works |
| 10 | In another new conversation ask the same question; when the box shows, choose Stop | The question reads "Not answered"; no box waits |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
In the web: Playbooks, uninstall and delete playbook A; Library, delete the two analyses saved here; delete the conversations used.
```
