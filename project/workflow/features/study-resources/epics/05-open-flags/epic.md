# Epic 05 · Flags by an agent and by hand

Feature: `study-resources` · Status: see `state.json`

## Goal

A flag is no longer only what a fixed rule finds. A person and an agent connected to Study leave a flag on a Conversation, a question or a step, with a kind in their own words, an urgency and why; remove one; and an agent marks a Conversation as reviewed. Study lists them with the rules, saying who found each.

## Why this is one testable unit

Each scenario is a request to the Assistant service or to the connector, read back with the reads of Study.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py study-resources up
```

Open: http://localhost:5374/study. Ready when: the page shows the title "Study".

## Scenarios

### S1 · An agent leaves a flag

- Given: a Conversation in the record
- When: the tool `study_add_flag` is called through the connector with a kind, an urgency and a note
- Then: the read of the Conversation and of the period list the flag with `foundBy` `agent` and the name the agent gave

### S2 · Removing it

- Given: that flag
- When: it is removed
- Then: the reads no longer list it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-flag-store-and-actions` | M | `03-reads/01-conversation-resources` | Leave a flag, remove a flag, mark a Conversation reviewed |
| `02-reads-carry-flags` | M | `05-open-flags/01-flag-store-and-actions`, `04-resource-rules/01-three-rules` | The reads list flags with the rules and say who found each |
| `03-connector-flag-tools` | M | `05-open-flags/02-reads-carry-flags` | The connector lets an agent flag, remove a flag and mark reviewed |
