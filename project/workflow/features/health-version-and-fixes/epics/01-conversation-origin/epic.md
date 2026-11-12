# Epic 01 · Conversations without an origin

Feature: `health-version-and-fixes` · Status: see `state.json`

## Goal

A person whose Assistant database still holds Conversations created before origins existed can open All conversations and see the list. The Assistant service removes those Conversations when it starts (they have no turns worth keeping and the sandbox never has them), and the list no longer trusts that every row has an origin, so a malformed row can never take the page down again (issue #29).

## Why this is one testable unit

The entry point is the Assistant database and the web's All conversations view. A person checks the database schema (the origin column is mandatory and no row lacks it) and watches the list render. No code knowledge is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py health-version-and-fixes up
```

Open: http://localhost:5274. Ready when: the Home page shows the Northgate Health sidebar and `curl http://localhost:3100/health` answers 200.

## Scenarios

### S1 · The migration leaves no Conversation without an origin

- Given: the stack of slot 1 is up and the Assistant database has run its migrations
- When: the person lists the Assistant's `conversations` table definition and counts the rows whose `origin` is null (see the validation of ticket 01 for the two commands)
- Then: the `origin` column is marked `not null` and the count is 0; the migrations table lists `0014_conversation_origin_required`

### S2 · All conversations renders with every Conversation it receives

- Given: the web is open on http://localhost:5274 with the Assistant enabled
- When: the person opens the Assistant dock and its All conversations list (the clock button)
- Then: the list renders, with its "On this page" and "Elsewhere" sections when there are Conversations, or the empty-list text when there are none; no "Unexpected Application Error" page

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-assistant-origin-cleanup` | M | none | Migration that deletes origin-less Conversations and their turns and makes `origin` mandatory; the service type stops admitting null |
| `02-web-origin-guard` | S | none | A row without an origin is listed under Elsewhere with only its turn count; a unit test renders it |
