# Epic 03 · Study answers what was made and used

Feature: `study-resources` · Status: see `state.json`

## Goal

The reads of Study answer, for a Conversation, what it made and what it used that was already there with every moment in order; for a question, what each step touched; for the period, the figures and the two lists; for one view or calculation, its use across Conversations. The export carries the same.

## Why this is one testable unit

Every scenario is one request to the Assistant service after one Conversation in the web.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py study-resources up
```

Open: http://localhost:5374/study. Ready when: the page shows the title "Study".

## Scenarios

### S1 · What a Conversation made and used

- Given: a Conversation in which the Assistant made a view and counted with an existing one
- When: `GET http://localhost:3200/study/conversations/<id>` is read
- Then: `resources` lists the new view as made here and the other as already there, and `moments` lists what was done in order, each with its question and step

### S2 · One view across Conversations

- Given: the same
- When: `GET http://localhost:3200/study/resources/view/<name>?range=today` is read
- Then: the answer counts the Conversations that used it, its uses by day and by way, what reads it and the Conversations

### S3 · The export

- Given: the same
- When: the export of the Conversation is downloaded
- Then: it has one line per thing made or used and one per moment

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-conversation-resources` | M | `02-record-resources/02-record-resource-moments` | The read of a Conversation lists what it made and used and the moments in order |
| `02-question-steps-touch` | S | `02-record-resources/02-record-resource-moments` | The steps of a question say what they touched |
| `03-period-resources` | M | `03-reads/01-conversation-resources` | The read of the period gives the figures and the two lists of what was made and used |
| `04-one-resource` | M | `03-reads/03-period-resources` | The read of one view or calculation across Conversations |
| `05-export-resources` | S | `03-reads/01-conversation-resources` | The export carries what was made and used and its moments |
