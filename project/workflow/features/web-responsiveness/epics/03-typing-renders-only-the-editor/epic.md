# Epic 03 · Typing in the code editor renders only the editor

Feature: `web-responsiveness` · Status: see `state.json`

## Goal

Typing in the code editor of a block no longer redraws the block list and the block's output on every key. The measurement recorded on issue #31 (2026-11-09) found no leak; what remains of that issue is the cost of each keystroke: 29 ms of main-thread work with no result on the page and 52 ms next to a 2,792-row result, in dev mode.

## Why this is one testable unit

The person verifies it on one page: the Editor of an analysis, typing in the code of the query block with its result on screen.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py web-responsiveness up
```

A new stack has no sample data. Load it once (run in `/home/andres/Helios/titration/.claude/worktrees/web-responsiveness`):

```sh
pnpm --filter @titration/fhir-load generate --out /tmp/fhir-out
pnpm --filter @titration/fhir-load load /tmp/fhir-out --url http://localhost:5470 --organization northgate-health
```

Open: http://localhost:5474/analyses/tests-pending-at-discharge/editor?block=tests-pending-at-discharge-b2. Ready when: the block list shows nine blocks. Press "Run" once and wait until block 2 reads "2,792 rows".

## Scenarios

### S1 · Typing next to a large result

- Given: block 2 selected with its result table shown, "Show code" pressed.
- When: the person holds a key down in the code editor for five seconds, then types a sentence at normal speed.
- Then: the characters appear as they are typed with no visible lag; the result table does not flicker; the line "The result below is from the last run. Run block to see your change." appears after the first key and stays.

### S2 · The edit is still known everywhere

- Given: the same page after S1.
- When: the person selects block 3 and comes back to block 2.
- Then: the code of block 2 still has the typed text, "Save version" is enabled, and nothing else on the page changed.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-web-keystroke-isolation` | M | `02-analysis-page-stays-responsive/01-web-block-list-isolation` | A keystroke renders neither the block list nor the block's output |
