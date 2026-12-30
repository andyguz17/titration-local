# Epic 06 · The screens of Study

Feature: `study-resources` · Status: see `state.json`

## Goal

The pages of Study show what the Assistant made and used and the open flags as the boards draw them: the week, one Conversation, one question, and a new page for one view or calculation across Conversations.

## Why this is one testable unit

A person walks the pages in the browser after one Conversation.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py study-resources up
```

Open: http://localhost:5374/study. Ready when: the page shows the title "Study".

## Scenarios

### S1 · Follow what a Conversation made

- Given: a Conversation in which the Assistant made a view and counted with an existing one
- When: the person opens Study, the Conversation, and looks at "What it made and used"
- Then: two groups, "Made here" and "Already there", and beside them everything in order, question by question; picking one leaves only its moments and shows what it is

### S2 · Flag a step by hand

- Given: the page of a question
- When: the person presses "Flag this step", writes what is wrong and saves
- Then: the flag shows above the steps with "By hand" and the person's name, and on the first page of Study its kind is in "Needs attention"

### S3 · One view across Conversations

- Given: the first page of Study
- When: the person switches to "What it made and used" and opens a view
- Then: a page with its figures, its uses day by day, how it was used, what reads it and the Conversations that used it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-conversation-section` | M | `03-reads/01-conversation-resources` | The page of a Conversation shows what it made and used |
| `02-question-steps` | S | `03-reads/02-question-steps-touch` | The steps of a question say what they touched |
| `03-week-lists` | M | `05-open-flags/02-reads-carry-flags` | The first page: one list of what needs attention, and what was made and used |
| `04-resource-page` | M | `03-reads/04-one-resource`, `06-screens/03-week-lists` | The page of one view or calculation across Conversations |
| `05-flags-on-screen` | M | `06-screens/01-conversation-section`, `06-screens/02-question-steps`, `06-screens/03-week-lists` | Flags on the screens: who found them, Remove, Flag this step, Copy a review request |
