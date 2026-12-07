# Epic 02 · The local sample comes in through HIE

Feature: `loads-through-hie` · Status: see `state.json`

## Goal

On an empty local stack one command loads the Northgate sample through an HIE source, the way a hospital's data arrives. Nothing writes resources straight into HFS, no views are loaded, and the Assistant answers the first question by making the views it needs.

## Why this is one testable unit

One command, then three places to look: its last line, the Sources page, and a question to the Assistant.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py loads-through-hie up
```

Open: http://localhost:5374. Ready when: the command ends with `healthy`.

## Scenarios

### S1 · One command loads the sample

- Given: the stack up with nothing loaded.
- When: in `/home/andres/Helios/titration/.claude/worktrees/loads-through-hie`, `pnpm --filter @titration/fhir-load load --hie http://localhost:5371`
- Then: it ends with a line starting `Loaded` that holds 32452 and `northgate-sample`.

### S2 · It is a source like any other

- Given: S1.
- When: open http://localhost:5374/data/sources
- Then: "Northgate sample" is listed, not late, with its transform as "None needed".

### S3 · No views, and the Assistant answers

- Given: S1; `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views` shows `{"items":[]}`.
- When: at http://localhost:5374 ask "How many laboratory orders were still pending when the patient was discharged, by month?"
- Then: an answer with numbers and an analysis on the right, at the first try; `/analyses/views` now lists the views it made.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-samples-folder` | S | none | The engine sees `apphost/hie/samples` of the checkout as `/samples` |
| `02-load-through-hie` | M | `02-local-loads/01-samples-folder` | `generate` writes NDJSON, `load` creates the HIE source and waits; nothing posts to HFS |
| `03-tests-and-docs` | M | `02-local-loads/02-load-through-hie` | Integration tests publish their own fixture; the matrix and READMEs follow |
