# Epic 01 · The Assistant's question box

Feature: `assistant-question-box` · Status: see `state.json`

## Goal

When the Assistant needs a decision only the person can make, it asks in one box inside the conversation: one question at a time, the answers as rows to pick, an answer of the person's own where the box has a foot, and the tag "Needs your answer". Nothing is sent until the last button (or the pick, in a box without a foot). Once answered the box is gone and the questions and answers read as one message of the person.

## Why this is one testable unit

A person opens a conversation in the web, brings the Assistant to ask (Publish on a playbook with assumptions gives a box with several questions; a question several saved analyses answer gives a box with one), and sees the box, the composer and the bubble with their own eyes. Nothing else of the product has to be understood to check it.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-question-box up
```

Open: http://localhost:6074. Ready when: the Start page shows the composer.

## Scenarios

The Assistant's own words (the question, its line of why, the answers it offers, the foot of the last question) differ on every run; check the structure and the texts quoted here, which the product draws.

### S1 · One question at a time

- Given: a playbook draft whose analysis holds a choice the Assistant made by itself (ask for a count and let it decide, for example, whether cancelled orders are counted)
- When: you choose Publish
- Then: a box appears on the Assistant's side with the title "Before I publish", the tag "Needs your answer", and when there are two questions "1 of 2" with two arrows, the Previous one dimmed. Only one question shows. The answer the Assistant assumed is already picked and carries "Assumed". The last row is a field "Something else…". The foot reads "Your answers become rules in the Guide." with "Publish as it is" and "Next"

### S2 · Pick, go on, go back

- Given: the box of S1 on its first question
- When: you pick another row, choose "Next", then the Previous question arrow
- Then: the row you picked was marked before leaving; the second question showed with "2 of 2"; back on the first, your pick is still marked. Nothing was sent: the Assistant has not worked again

### S3 · The composer while it waits

- Given: the box of S1
- When: you look at the composer, on the first and then on the second question
- Then: its placeholder reads "Answer here, or pick an answer above" and the line under it "The Assistant is waiting for your answer above · 1 of 2", then "· 2 of 2"

### S4 · Answered

- Given: the last question in view with an answer for every question
- When: you choose the last button
- Then: the box is gone; one message on your side lists each question in small type with its answer under it; the Assistant works and answers

### S5 · One question, no foot

- Given: two saved analyses that started from the same playbook, and a new conversation
- When: you ask a question both answer and the Assistant asks which
- Then: the box is titled "Which one do you want to work on?", has no foot and no "Something else…" row; the line under the composer reads "The Assistant is waiting for your answer above" with no count. Picking a row is the answer: the box becomes your message with the title in small type and the answer under it

### S6 · In your own words

- Given: a waiting box with a foot, on its first of two questions
- When: you type an answer in "Something else…" and choose "Next"; on the second you type an answer in the composer and send it
- Then: both are taken as your answers and show in your message as you wrote them

### S7 · It survives a reload, and can be left

- Given: a waiting box
- When: you reload the page; then you choose Stop
- Then: after the reload the box still waits on its first question; after Stop the question reads "Not answered"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-box-component` | M | none | The box in `@helios/ui`, with the boards as stories |
| `02-answers-bubble-and-waiting-line` | S | none | The bubble of answers, the tag "Needs your answer", the sentence under the composer |
| `03-ask-tool-carries-the-box` | L | none | `ask_person` carries a whole box and brings back one answer per question |
| `04-box-in-the-conversation` | M | `01-question-box/01-box-component`, `01-question-box/02-answers-bubble-and-waiting-line`, `01-question-box/03-ask-tool-carries-the-box` | The web draws the waiting box, sends the answers together and shows the bubble |
