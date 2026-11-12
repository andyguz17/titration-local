# Epic 02 · Selection context and starters

Feature: `assistant-selection-ask` · Status: see `state.json`

## Goal

The selection is part of the Conversation, not only of the browser. Every turn sent while the chip is attached carries `context.selection` (kind, block id, label, excerpt); the service validates it, stores it with the turn and shows it in each Conversation summary. The service catalog gains a selection kind: asking for `page=analysis-document&selection=text` returns the four text starters, `selection=chart-point` the four chart point starters, and a kind nobody seeded returns the page's starters. The empty Conversation opened from a selection reads "Ask about the selected text" and "Answers stay here." with those starters; clicking one sends it with the selection, and the Assistant's answer is about the selected sentence.

## Why this is one testable unit

Observable through `GET /catalog`, `GET /conversations` and `GET /conversations/:id` with curl, and through the empty Conversation in the browser. The model is only needed for the last scenario.

## Start

Same as epic 01 (worktree `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`, the three containers, the three servers, the Assistant on 3010 with `ANTHROPIC_API_KEY` inherited, the web on 5184 with `VITE_ASSISTANT_ENABLED=true`).

Open: http://localhost:5184/analyses/tests-pending-at-discharge/document. Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"` and `"configured":true`, and the Document shows.

`H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Scenarios

### S1 · Starters per selection kind from the catalog

- Given: the Assistant service running with its migrations applied
- When: `curl -s "http://localhost:3010/catalog?page=analysis-document&selection=text" $H`
- Then: `starters` is exactly, in order: "Cite the run", "Explain this passage", "Rewrite it", "Make it shorter"
- When: the same with `selection=chart-point`
- Then: "Explain this point", "Rows behind it", "Why it changed", "Annotate"
- When: the same with `selection=table-row` (nobody seeded it)
- Then: the page's own starters, exactly as without `selection`

### S2 · The empty Conversation shows them

- Given: the Document, a sentence of "Interpretation and recommended interventions" selected
- When: the person presses Ctrl+I
- Then: the Conversation reads "Ask about the selected text", under it "Answers stay here.", and the four text starters; removing the chip changes the title back to the page's and the starters to the page's

### S3 · The selection reaches the service and the answer is about it

- Given: S2
- When: the person clicks the starter "Explain this passage" and waits for the answer (up to 60 s)
- Then: the answer mentions a Friday review or pending tests; `GET /conversations/<id>` shows the turn's `context.selection` with `kind` `text`, `id` `tests-pending-at-discharge-b8`, `label` `Selected text` and an `excerpt` containing "Friday review"; `GET /conversations` shows `selection` `{kind, id, label}` on that Conversation's summary; the Assistant terminal has no line containing "Friday review"

### S4 · Invalid selections are refused

- When: a turn is posted with `context.selection` missing `id`
- Then: 400 with code `invalid_body`, the same as any invalid context

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-turn-selection-contract` | L | epic 01 `03` | `context.selection` on turns, stored, in summaries, in the web contract and sent by the web; ADR 0018 amendment |
| `02-selection-starters-catalog` | M | none | Catalog `selection` dimension, migration 0013 with the eight starters, `GET /catalog?page&selection` |
| `03-selection-starters-in-conversation` | M | `01`, `02` | Empty Conversation by kind with its starters; catalog fetched per page and selection |
