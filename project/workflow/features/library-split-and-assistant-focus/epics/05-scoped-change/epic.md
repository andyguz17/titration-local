# Epic 05 · A change touches only what is open

Feature: `library-split-and-assistant-focus` · Status: see `state.json`

## Goal

Over the composer a bubble says what the next message is about ("On <name>" or "On the conversation"), and a change request applies only to that item unless the person names another or asks for all.

## Why this is one testable unit

A person sees the bubble change with the right side and checks that a change touched one analysis only.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py library-split-and-assistant-focus up
```

Open: http://localhost:5274. Ready when: the page shows the menu and the composer. Data: load the sample through HIE so HFS has patients (orchestrator step).

## Scenarios

### S1 · Bubble

- Given: a conversation with an analysis open on the right
- When: the person looks over the composer
- Then: a bubble in the accent tint reads On <analysis name>; it changes when a report is opened; with nothing open it reads On the conversation

### S2 · Only the open one

- Given: five analyses in one conversation, each with a Name column, one open
- When: the person sends "remove the name column"
- Then: only the open analysis gets a new version

### S3 · Naming another

- Given: the same
- When: the person asks to remove it from all of them
- Then: every analysis gets a new version

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-context-bubble` | S | `04-auto-scroll/01-conversation-scroll` | The context bubble over the composer |
| `02-change-only-what-is-open` | L | `05-scoped-change/01-context-bubble` | The Assistant changes only the item in view |
