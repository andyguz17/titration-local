# Validation 05 · Flags on the screens: who found them, Remove, Flag this step, Copy a review request

Feature: `study-resources` · Epic: `06-screens` · Ticket: `05-flags-on-screen`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200 with `study.record` `"on"`.

## Preconditions

- In the web (http://localhost:5374) start a new conversation and ask: "Make a new view named study_check_flagui with the id and gender of every Patient. Then, in a new analysis, count the patients by gender using a view that already exists." Wait until the Assistant has finished its answer. Take the Conversation's `id` from `curl -s "http://localhost:3200/study/period?range=today"` (the newest one).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/study, the Conversation of the precondition, its first question, pick the first step and click "Flag this step" | a form opens under the title of the step with "What is wrong, in a few words", "How urgent" with Watch picked, "Why", "Save flag" and "Cancel" |
| 2 | Click "Save flag" with nothing typed | nothing is saved and the first field says it is needed |
| 3 | Type "Check by hand" and a reason, click "Save flag" | the form closes; above the lanes a flag "Check by hand" with "By hand" and "Remove" |
| 4 | Open http://localhost:5374/study with "Today" picked | "Needs attention" lists "Check by hand" with the mark "By hand" |
| 5 | Go back to the question and click "Remove" on the flag, then reload | the flag is gone |
| 6 | Open the Conversation and click "Copy a review request" | the button says "Copied" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
