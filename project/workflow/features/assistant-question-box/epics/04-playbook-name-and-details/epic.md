# Epic 04 · The Assistant names the playbook and writes its details

Feature: `assistant-question-box` · Status: see `state.json`

## Goal

A person who starts a playbook, with one message or with Save as playbook on an analysis, does not fill anything in: in that same turn the Assistant names the playbook and writes what it is for, the questions it answers and the Guide, and keeps them in line as the work goes on. A name the person gives is theirs and the Assistant never changes it again. What the Assistant decided on its own that only a person can decide is stored as an assumption, so Publish can ask it (epic 05). Details looks as it does today.

## Why this is one testable unit

Everything is seen in the playbook studio: the name in the header with the words beside it, the lines at the end of the Assistant's turn, the filled fields of Details, and the name that stays after a rename. No code knowledge is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-question-box up
```

Open: http://localhost:6074. Ready when: the Start page shows with the composer.

## Scenarios

What the Assistant writes (the name, the purpose, the questions) is its own; check that it is there, never its words.

### S1 · The first message names and describes the playbook

- Given: Playbooks, New playbook, nothing written yet
- When: the person writes "I want a playbook about the lab tests that are still pending when patients leave" and the turn ends
- Then: the header shows a name with "named by the Assistant · double click to rename" beside it; the list at the end of the turn has "Named this playbook" followed by that name, and "Wrote what it is for, the questions it answers and the Guide, from what we built · Details"; choosing "Details" in that line opens Details with Name, What it is for and Questions it answers filled

### S2 · Details has no Guide

- Given: the playbook of S1 with Details open
- When: the person reads the fields
- Then: there is no field "Guide for the Assistant", no "Read the whole Guide" and no "assumed by the Assistant"; the composer's placeholder reads "Say what to change in the playbook or its details"; Source lists the Guide file

### S3 · Rename by double click

- Given: the playbook of S1
- When: the person double clicks the name in the header, types "Most Common Pending Tests" and presses Enter
- Then: the header shows the new name without "named by the Assistant"; the conversation shows "Renamed by you · the Assistant no longer changes the name"

### S4 · The name stays

- Given: the playbook renamed in S3
- When: the person asks "Add an analysis of how long results take after discharge" and the turn ends
- Then: the header still reads "Most Common Pending Tests"; no line "Named this playbook" appears in that turn

### S5 · Save as playbook brings the Assistant in

- Given: a conversation with an analysis open, made by asking a question
- When: the person chooses "Save as playbook"
- Then: the conversation shows "You chose Save as playbook" once, the Assistant works with no message typed, and when it ends Details has What it is for and Questions it answers filled

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-name-origin-and-assumptions-stored` | M | none | A playbook keeps who gave its name and which Guide points are assumptions; the Assistant is told both |
| `02-assistant-writes-and-keeps-details` | M | `04-playbook-name-and-details/01-name-origin-and-assumptions-stored` | Guideline: name, purpose, questions and Guide written in the first turn and kept in line |
| `03-name-in-the-header-and-turn-lines` | M | `04-playbook-name-and-details/01-name-origin-and-assumptions-stored` | The words beside the name, rename by double click, the three lines of the turn, the placeholder |
| `04-save-as-playbook-starts-a-turn` | S | `04-playbook-name-and-details/02-assistant-writes-and-keeps-details` | Save as playbook starts a turn of the Assistant |
| `05-boards-and-briefs-without-the-guide` | S | none | Board P8, briefs and ADR 0038 corrected: the Guide is not shown in Details |
