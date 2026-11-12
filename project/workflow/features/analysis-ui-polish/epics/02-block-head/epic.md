# Epic 02 · The block head in two lines, five actions visible, the rest under ⋯

Feature: `analysis-ui-polish` · Status: see `state.json`

## Goal

In the Editor, the head of the selected block reads in two lines: the kind, "Unsaved changes" and the clinical-draft badge on the first line with the actions on the right in one row, the title under them at full width. Five actions stay visible (in the Document as an icon, Ask to add, Show or Hide code, Run block, ⋯) and the ⋯ menu holds Add block after, Move up, Move down and Delete block. Issue #41 closes.

## Why this is one testable unit

A person opens the Editor, selects a commentary block that carries unsaved changes and a clinical-draft badge, and sees one clear head: no wrapped buttons, the title not squeezed, the menu with the four moved actions, each of which still works.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`, in a terminal where `ANTHROPIC_API_KEY` is set (the key is never printed):

```sh
source /home/andres/Helios/titration/.claude/toolchain/env.sh
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
python3 /home/andres/Helios/titration/.claude/workflow/features/analysis-ui-polish/start_stack.py
```

Open: http://localhost:5174/analyses/tests-pending-at-discharge/editor. Ready when: `http://localhost:5174` answers 200 and `http://localhost:3000/health` contains `"database":"available"` (up to 3 minutes). Browser window 1440 × 900.

## Scenarios

### S1 · One clear head with badges

- Given: the Editor with block 1 (Commentary) selected, its code edited so the head says "Unsaved changes" (open Show code, type a space at the end of the text)
- When: the person looks at the block head
- Then: the first line reads "1 · Commentary · Unsaved changes" on the left and, if the block is a clinical draft, its badge beside it; on the right, one row with the Document icon button, "Ask to add" and "⋯"; the title is on the second line, full width, not squeezed; nothing wraps.

### S2 · The menu holds the moved actions and they work

- Given: block 2 (Query) selected
- When: the person presses "⋯" (Block actions)
- Then: a menu lists Add block after, Move up, Move down and Delete block in that order, Delete block in the danger colour; pressing Move down puts the block third in the list and the detail follows it; pressing "⋯" then Move up puts it back; Escape closes the menu.

### S3 · Read-only and permissions

- Given: History, a version selected, "Open read-only"
- When: the person looks at a block head
- Then: only "Show code" is in the actions row; no "⋯".

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-stacked-detail-head` | M | none | `@helios/ui` list-detail header gets a stacked layout: meta row with the actions, title below |
| `02-block-actions-menu` | M | `02-block-head/01-stacked-detail-head` | `BlockDetail` uses it with the decided visible set and the ⋯ menu |
