# Validation 03 · The queue and "Send now"

Feature: `conversation-page` · Epic: `04-the-whole-answer` · Ticket: `03-queue-and-send-now`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200.

## Preconditions

- The browser window is 1440 px wide. Other validations use the same stack at the same time: this one works only in the conversations it creates and never opens a row of Recent.
- "The composer" is the text field named "Message to the Assistant". "Send" a message means type it in the composer and press Enter (while the Assistant works the composer shows Stop, not Send; Enter is the way).
- "Working" means the composer shows the Stop button. "A waiting message" is a message of the person in the thread that carries the word "Waiting" and a button "Send now"; its remove control is its other button. Count waiting messages by counting "Send now" buttons. The text "Waiting for your answer" is something else and never counts.
- The long request, used to keep the Assistant working: "For our patients, list the ten most common conditions, the ten most common medications and the ten most common procedures, each with its count, and then the number of encounters per year."
- Starting over: several steps must be done while the Assistant is still working. If the Stop button is already gone before the step's action could be done, start a new conversation (open http://localhost:5474/ and send the long request again) and redo the steps of that part from its first step. Up to three attempts per part; on the third attempt send instead "Create an analysis of patients by gender and by age group", press "Approve plan" when the Plan shows (if the Assistant asks a question first, press its first option), and do the part's steps while its steps run. A part that could not be done in three attempts is a failure.
- If the Assistant shows a question with options during a wait, press its first option and keep waiting; that does not fail a step. Wording of answers is never checked.

## Steps

Part A · two messages wait and are sent in order

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/ and send the long request | The address becomes `http://localhost:5474/conversations/<id>`; the request shows in the thread and the composer shows Stop |
| 2 | While working, send "How many patients do we have?" and then send "How many encounters do we have?" | Two waiting messages show at the end of the thread, below the long request: first "How many patients do we have?", then "How many encounters do we have?". Each has the word "Waiting", "Send now" and a second button. The composer is empty and still shows Stop. Neither has a "Worked for" line |
| 3 | Do nothing; wait until exactly one "Send now" button is left (up to 150 s) | "How many patients do we have?" is now a question of the thread with no "Waiting" mark, placed after the long request and its answer; "How many encounters do we have?" is still waiting, after it. The long request shows a "Worked for" line and no "Stopped" status |
| 4 | Do nothing; wait until no "Send now" button is left (up to 150 s) | "How many encounters do we have?" is a question of the thread with no "Waiting" mark, after "How many patients do we have?" |
| 5 | Wait until the Stop button is gone from the composer (up to 150 s) | The thread reads, in order: the long request, "How many patients do we have?", "How many encounters do we have?"; each is followed by its own "Worked for" line and answer; nothing reads "Waiting" |

Part B · Send now

| # | Do | Expect |
|---|---|---|
| 6 | Open http://localhost:5474/ and send the long request | A new conversation address; the composer shows Stop |
| 7 | While working, send "How many patients do we have?" | One waiting message with that text, "Waiting", "Send now" and a second button |
| 8 | While still working, press "Send now" | No "Send now" button is left. The long request's turn shows the status "Stopped" (or, on the third attempt with a Plan, its card reads "Stopped after step"). "How many patients do we have?" is the last question of the thread, without "Waiting", and the composer shows Stop for it |
| 9 | Wait until the Stop button is gone from the composer (up to 120 s) | "How many patients do we have?" has its own "Worked for" line and answer; the long request still shows its stopped status |

Part C · remove, Stop holds the queue, reload drops it

| # | Do | Expect |
|---|---|---|
| 10 | Open http://localhost:5474/ and send the long request | A new conversation address; the composer shows Stop. Note the address |
| 11 | While working, send "Remove me please" and then send "Keep me waiting" | Two waiting messages, in that order |
| 12 | While still working, press the remove control (the button that is not "Send now") of "Remove me please" | "Remove me please" is no longer anywhere in the thread; "Keep me waiting" is the only waiting message; the composer still shows Stop |
| 13 | While still working, press Stop in the composer | The composer shows Send. The long request's turn shows the status "Stopped" (or its Plan card reads "Stopped after step"). "Keep me waiting" is still a waiting message with "Send now" |
| 14 | Wait 15 seconds and read the thread | "Keep me waiting" is still waiting: it was not sent by itself; the composer still shows Send |
| 15 | Reload the page and wait for the thread (up to 30 s) | The same address; the long request and its stopped status show; there is no "Send now" button and the texts "Keep me waiting" and "Remove me please" are nowhere on the page |
| 16 | Send the long request again and, while working, send "Sent after a stop"; then, while still working, press Stop in the composer. If the answer ended before "Sent after a stop" was sent, repeat this step (three attempts at most) | "Sent after a stop" is a waiting message and the composer shows Send |
| 17 | Press "Send now" on "Sent after a stop" | It becomes the last question of the thread without "Waiting"; the composer shows Stop; no "Send now" button is left |
| 18 | Wait until the Stop button is gone from the composer (up to 120 s), then read every question of the thread | "Sent after a stop" is the last question and has its own "Worked for" line and answer. "Remove me please" and "Keep me waiting" are not among the questions |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (conversations cannot be deleted from the product yet; the ones created here stay on the slot's volume)
```
