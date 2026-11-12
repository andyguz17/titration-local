# Epic 04 · The Assistant does not lie about a view that is not available

Feature: `hfs-upgrade-and-view-failures` · Status: see `state.json`

## Goal

The Assistant sees the same state the person sees. For a view that is not available it does not read it, does not plan on it and does not state or estimate its data. It says in plain words that the view is not available right now, offers another view when one really answers the question, and otherwise says so and stops there.

## Why this is one testable unit

A Conversation in the Assistant panel, with one broken view published on the stack's HFS. Everything checked is what the Assistant answers and whether a Plan is proposed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-upgrade-and-view-failures up
```

Open: http://localhost:5274. Ready when: `curl -s http://localhost:3100/health` answers 200 and the Assistant panel accepts a message.

Publish the broken view first (the command is in `epics/02-views-survive-a-broken-view/epic.md`, Start). `broken_view` is built from Practitioner, like the sample view `providers`.

## Scenarios

### S1 · Asked which views there are

- Given: `broken_view` is published; a new Conversation on http://localhost:5274/analyses.
- When: the person writes "Which views can I use?".
- Then: the answer names the sample views and says `broken_view` is not available right now. It gives no row count for `broken_view`.

### S2 · Asked for the broken view's data

- Given: the same Conversation.
- When: the person writes "How many rows does broken_view have?".
- Then: the answer says the view is not available right now. It states no number of rows for it and does not say the view is empty or does not exist.

### S3 · The broken view is needed and an alternative exists

- Given: the same Conversation.
- When: the person writes "Count the practitioners using broken_view."
- Then: the answer says `broken_view` is not available right now and offers `providers` instead, or answers from `providers` and says it used that view. Nothing is presented as coming from `broken_view`.

### S4 · Without the broken view

- Given: `broken_view` was removed; a new Conversation.
- When: the person writes "Which views can I use?".
- Then: the answer names the sample views and mentions no view that is not available.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-mcp-view-tools` | S | `02-views-survive-a-broken-view/01-list-views-availability`, `02-views-survive-a-broken-view/02-data-profile-availability` | The view tools hand over the availability and say what it means |
| `02-assistant-rule` | M | `04-assistant-view-not-available/01-mcp-view-tools` | The rule in the Assistant's instructions, pinned by its spec |
