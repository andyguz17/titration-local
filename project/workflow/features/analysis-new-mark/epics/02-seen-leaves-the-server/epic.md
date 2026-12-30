# Epic 02 · Seen leaves the server

Feature: `analysis-new-mark` · Status: see `state.json`

## Goal

Nothing on the server keeps or answers Seen: the address that kept it is gone, an analysis no longer says which blocks a person has seen, and the published contract names none of it.

## Why this is one testable unit

It is checked with three requests against Titration and one look at the contract file; no page is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-new-mark up
```

Open: http://localhost:5762/health. Ready when: it answers 200.

## Scenarios

### S1 · The address is gone

- Given: an analysis with a version 2 exists (made in epic 01, S1); its id is in the page address
- When: `curl -s -o /dev/null -w '%{http_code}' -X PUT http://localhost:5762/analyses/<id>/versions/2/differs/abc/seen`
- Then: `404` or `405`

### S2 · The analysis no longer says what was seen

- Given: the same analysis
- When: `curl -s http://localhost:5762/analyses/<id>` is read
- Then: the answer has `differs` with at least one block, and the word `seen` appears nowhere in it

### S3 · The contract

- Given: the worktree
- When: `grep -c -i 'seen' services/titration/openapi/titration.json`
- Then: `0`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-retire-seen` | M | `01-mark-and-count/03-latest-version-only` | Use case, endpoint, table, field, contract and generated clients removed |
