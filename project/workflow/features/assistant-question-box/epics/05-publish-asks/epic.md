# Epic 05 · Publish asks instead of refusing

Feature: `assistant-question-box` · Status: see `state.json`

## Goal

On a playbook with at least one analysis and something not yet published, Publish can always be pressed. Pressing it brings the Assistant in: it writes whatever is missing itself, asks in the question box what only a person can decide (its own assumptions, an analysis that no longer runs), turns the answers into rules, counts again when an answer changes a number, and publishes and installs the playbook. "Publish as it is" publishes at once and keeps the assumptions. With nothing open it publishes with no question.

## Why this is one testable unit

A person checks it from the playbook studio alone: the Publish button and what it says, the tag "You chose Publish" in the conversation, the box titled "Before I publish", the header while it waits, and the published state. No code is read. The Assistant's own sentences are never checked; only what the product draws.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-question-box up
```

Open: http://localhost:6074. Ready when: the Start page loads and the composer accepts text. The sample data is loaded (the Data page shows patients).

## Scenarios

The Assistant decides what it assumes, so S1 has two valid outcomes. Check the product-drawn parts of whichever happens.

### S1 · Publish is on and brings the Assistant in

- Given: a new playbook made with one message that leaves a choice open, for example "I want a playbook about the lab tests that are still pending when patients leave", with its first analysis shown
- When: the person looks at Publish, then presses it
- Then: Publish could be pressed and carried no note saying why it is off; the conversation shows the tag "You chose Publish" once, on the person's side; the Assistant works. Either a box titled "Before I publish" with the tag "Needs your answer" appears, or the playbook is published with no question

### S2 · The questions of Publish

- Given: the box "Before I publish" of S1
- When: the person reads the box, the header and the composer
- Then: one question is in view; with several, the head says "1 of N"; when one answer is the Assistant's assumption it carries "Assumed" and is already picked; the last row is the field "Something else…"; the foot reads "Your answers become rules in the Guide." with "Publish as it is" and the button that goes on; the header shows "Publishing · waiting for N answers" where Publish was; the composer's placeholder reads "Answer here, or pick an answer above" and under it "The Assistant is waiting for your answer above" (with " · 1 of N" when N is more than one)

### S3 · Answered and published

- Given: the box of S2
- When: the person answers every question and presses the last button
- Then: the box is gone and the answers show as one bubble of the person; no Plan asks for a second approval; the Assistant works; the turn ends with one list of what changed whose last line reads "Published for <Organization> and installed · version 1.0.0"; the button reads "Published" and cannot be pressed; the header subtitle reads "Playbook · version 1.0.0 · published for <Organization>"; the line under the composer reads "Published. A change you ask for now makes the next version, not published until you choose Publish."; the playbook is in Playbooks as installed

### S4 · Publish as it is

- Given: a second new playbook brought to the box "Before I publish"
- When: the person chooses "Publish as it is"
- Then: the box closes with no further question and the playbook is published and installed, with the same published state as S3

### S5 · The waiting state survives a reload

- Given: the box of S2, unanswered
- When: the person reloads the page
- Then: the box is still waiting and the header still shows "Publishing · waiting for N answers"

### S6 · No analysis

- Given: New playbook, before the first message (no analysis)
- When: the person looks at Publish
- Then: it cannot be pressed

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-publish-no-longer-refuses` | M | `04-playbook-name-and-details/01-name-origin-and-assumptions-stored` | Publish refuses only for no analysis or a taken name; the Assistant reads what is open, turns an assumption into a rule, publishes without a broken analysis or keeping assumptions |
| `02-publish-always-on-starts-a-turn` | M | `05-publish-asks/01-publish-no-longer-refuses`, `04-playbook-name-and-details/04-save-as-playbook-starts-a-turn` | Publish always on, starts a turn of the Assistant, the header waits for answers, the published state |
| `03-publish-turn-guideline` | M | `05-publish-asks/02-publish-always-on-starts-a-turn`, `01-question-box/04-box-in-the-conversation` | The Assistant's guideline for the Publish turn: write what is missing, ask in the box, publish |
