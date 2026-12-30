# Epic 01 · Where I looked

Feature: `assistant-never-invent` · Status: see `state.json`

## Goal

When the data does not hold all of what was asked, the Assistant can show a list "Where I looked" under its answer: one row per place it read, with a small check mark, the place's name and one smaller line. The list stays when the Conversation is reopened.

## Why this is one testable unit

A person asks a question in the Conversation page and sees the list under the answer, then reloads and sees it again. The component also shows in Storybook with example rows.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-never-invent up
```

Open: http://localhost:5774. Ready when the Conversation page answers and the Assistant is reachable on http://localhost:3600.

## Scenarios

The Assistant answers differently each time. Nobody checks its wording. What is checked is that when it gives the list, the product draws it correctly and keeps it.

### S1 · The list is drawn

- Given: the sample data loaded (patients present), a new Conversation
- When: the person asks "Which collectors have the most contaminated blood cultures?"
- Then: the answer appears; if the Assistant gave places, they show under the answer as rows with a check mark, a name and a smaller line, a hairline between rows; no analysis opens on the right. The person reads the rows and the "Worked for N s" steps and confirms each row is a place that was read

### S2 · The list survives a reload

- Given: S1 produced a list
- When: the person reloads the page and opens the same Conversation
- Then: the same rows show under the same answer

### S3 · No list on a normal answer

- Given: the same Conversation
- When: the person asks something the data holds (for example how many patients there are)
- Then: the answer carries no "Where I looked" list

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-places-tool-and-turn` | L | none | The tool, the event, the stored turn, the contract |
| `02-places-list-component` | M | none | The `@helios/ui` list |
| `03-places-in-the-answer` | M | 01, 02 | The list drawn under the answer and on reopening |
