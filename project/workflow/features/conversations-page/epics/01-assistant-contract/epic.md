# Epic 01 · The Assistant's contract for the list of conversations

Feature: `conversations-page` · Status: see `state.json`

## Goal

The Assistant service lists the conversations of an Organization with the first question of each, a search, a date range, pages and a total, with no cap of 200; it renames one conversation; and it deletes one or several, stopping any turn in progress first. A decision record writes the contract down. Nothing changes in the browser yet: the page comes with epic `02-page`.

## Why this is one testable unit

Everything is seen with HTTP requests against the Assistant service: what a request sends, the status code and the JSON that come back. The decision record is read as a file.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversations-page up
```

Open: http://localhost:3400 (the Assistant service, with `curl`). Ready when: `GET http://localhost:3400/health` answers 200.

Every request below carries the headers `X-Organization-Id: demo-epic-01` and `X-User-Id: andy`; a turn also carries `X-User-Role: editor`.

## Scenarios

### S1 · The list, in pages, with a total

- Given: three conversations created with `POST /conversations` and the body `{"origin":{"path":"/tasks","label":"Tasks"}}`, and the question "Reply with the single word walrus." sent to the last one with `POST /conversations/{id}/turns` (body `{"text":"Reply with the single word walrus.","context":{"page":{"path":"/tasks","label":"Tasks","kind":"tasks"}}}`)
- When: the person requests `GET /conversations?limit=2`, then the same address with `&cursor=` and the `nextCursor` of the first answer
- Then: the first answer is 200 with two conversations, `"total": 3` and a `nextCursor` that is a string; its first conversation carries `"firstQuestion": "Reply with the single word walrus."`. The second answer has the one remaining conversation, `"firstQuestion": null`, `"total": 3` and `"nextCursor": null`

### S2 · Search and dates

- Given: the three conversations of S1
- When: the person requests `GET /conversations?q=WALRUS`, then `GET /conversations?updatedTo=` followed by the `updatedAt` of the newest conversation
- Then: the search answers one conversation and `"total": 1`; the date range answers the two older conversations and `"total": 2`. `GET /conversations?limit=0` answers 400 with `"code": "invalid_request"`

### S3 · Rename

- Given: a conversation of S1 that has no turn, and its `updatedAt`
- When: the person sends `PATCH /conversations/{id}` with `{"title":"  Sepsis review  "}`, then sends it a first question and waits for the answer
- Then: the rename answers 200 with `"title": "Sepsis review"` and the same `updatedAt`; after the question, `GET /conversations/{id}` still shows `"title": "Sepsis review"`. A title of 121 characters answers 400 with `"code": "invalid_title"`

### S4 · Delete, all or nothing

- Given: the three conversations of S1
- When: the person sends `POST /conversations/delete` with two of the ids and the id `does-not-exist`, then again with only the two ids
- Then: the first answers 404 with `"code": "conversation_not_found"` and `GET /conversations` still shows `"total": 3`; the second answers 204, `GET /conversations` shows `"total": 1` and `GET /conversations/{id}` of a deleted one answers 404

### S5 · Another Organization

- Given: the conversation left by S4
- When: the same list, rename and delete requests are sent with `X-Organization-Id: demo-epic-01-other`
- Then: the list answers `"conversations": []` and `"total": 0`; the rename and the delete answer 404 with `"code": "conversation_not_found"`; with the first Organization the conversation is still listed with its title

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-decision-record` | S | none | A decision record amends ADR 0018 with the contract, reopens the deletion ADR 0016 rejected and records the logging rule |
| `02-list` | M | `01-assistant-contract/01-decision-record` | `GET /conversations` with the first question, search, date range, pages and total; no cap |
| `03-rename` | M | `01-assistant-contract/01-decision-record` | `PATCH /conversations/:id`; the name set by hand survives later turns |
| `04-delete` | L | `01-assistant-contract/01-decision-record` | `POST /conversations/delete`; turns in progress stopped, everything removed in one transaction, all or nothing |
