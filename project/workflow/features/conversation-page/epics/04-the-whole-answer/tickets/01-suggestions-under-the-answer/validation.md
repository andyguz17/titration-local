# Validation 01 · Suggestions under the answer

Feature: `conversation-page` · Epic: `04-the-whole-answer` · Ticket: `01-suggestions-under-the-answer`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200.

## Preconditions

- The browser window is 1440 px wide. Other validations use the same stack at the same time: this one works only in the conversation it creates in step 1 and never opens a row of Recent.
- "The composer" is the text field named "Message to the Assistant". "Send" a message means type it in the composer and press Enter.
- "The answer has ended" means the composer shows the Send button and no Stop button. Wording of answers and of suggestions is never checked.
- "The group" is the group named "You could ask next" with its buttons.
- If the Assistant shows a question with options instead of answering, press its first option and keep waiting; that does not fail a step.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/, send "How many patients do we have?" | The address becomes `http://localhost:5474/conversations/<id>` and the question shows in the thread. Note the address |
| 2 | Wait until the Stop button is gone from the composer (up to 120 s) | A line starting "Worked for" and an answer show under the question; the status "Stopped" or a Retry link is not shown |
| 3 | Read the thread under the answer. If there is no group, send "How many encounters do we have, and what could I ask next?", wait until the Stop button is gone (up to 120 s) and read again; repeat once more with "How many observations do we have? Suggest what I could ask next." if needed (three questions at most) | The group shows under the last answer with one, two or three buttons, each with text. No group after three questions is a failure. Note the text of every button, in order |
| 4 | Count the groups "You could ask next" on the page | Exactly one, and it is below the last answer, not below an earlier one |
| 5 | Reload the page and wait for the thread (up to 30 s) | The same address; the group shows under the last answer with the same button texts in the same order as noted in step 3 |
| 6 | Note how many questions the thread has, then press the first button of the group | A new question with exactly the text of that button is the last question of the thread; the composer is empty and shows Stop; no group "You could ask next" is on the page |
| 7 | Wait until the Stop button is gone from the composer (up to 120 s) | The new question has its own "Worked for" line and answer. The page shows at most one group; if one shows, it is below this last answer and has one to three buttons |
| 8 | Open http://localhost:5474/, then open the address noted in step 1 again | The thread shows every question of this validation in the order they were asked, the question from step 6 among them, and at most one group, below the last answer |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (conversations cannot be deleted from the product yet; the one created here stays on the slot's volume)
```
