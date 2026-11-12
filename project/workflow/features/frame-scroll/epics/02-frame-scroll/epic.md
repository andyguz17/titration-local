# Epic 02 · The frame owns the scroll

Feature: `frame-scroll` · Status: see `state.json`

## Goal

Only the long content moves. The topbar never scrolls. A list-and-detail page keeps its head; its list scrolls on its own and its detail keeps the header at the top and previous/next at the foot while the rest scrolls. Inside an analysis the head, the views line and the parameters stay in Editor, Document, Runs and History. In a block detail the head, the code (when shown) and the failure notice stay; only the output scrolls, under a column header that sticks, with the data line visible beneath. The Assistant dock keeps its own scroll. Every `ListDetail` page gets the rule from the component, not page by page.

## Why this is one testable unit

A person opens the Editor with a result of about 80 rows, scrolls the rows and sees that the head, the list and the block commands never leave the screen, that the page's own scrollbar is gone, and that Sources and the Document view behave the same way.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/frame-scroll`, in a terminal where `ANTHROPIC_API_KEY` is set (the key is never printed):

```sh
source /home/andres/Helios/titration/.claude/toolchain/env.sh
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
python3 /home/andres/Helios/titration/.claude/workflow/features/frame-scroll/start_stack.py
```

Open: http://localhost:5194/analyses, then the first analysis and its Editor. Ready when: `http://localhost:5194` answers 200 and `http://localhost:3020/health` contains `"database":"available"` (up to 3 minutes). Browser window 1440 × 900.

## Scenarios

### S1 · Reading a long result keeps the frame

- Given: the Editor of an analysis with a query block whose result has about 80 rows (precondition: add a Query block after block 1 with `SELECT a.* FROM <view> a, <view> b LIMIT 80`, where `<view>` is the first name listed under the Data tab, and run it)
- When: the person scrolls the rows with the mouse wheel over the table until the last row is visible
- Then: the topbar, the analysis head (title, Save version, Publish, Ask, Run), the views line (Editor, Document, Runs, History), the parameters, the block list on the left and the block head with its commands (Remove from document, Add block after, Run block) are all still on screen; the table's column headers stay visible at the top of the rows; the data line `80 rows` stays visible under the rows; previous/next stays at the foot; the page itself has no vertical scrollbar.

### S2 · The block list scrolls on its own

- Given: the same Editor, window height reduced to 500 px (so the block list is taller than the space)
- When: the person scrolls over the block list
- Then: the list moves, the detail does not, the head does not; the selected block stays highlighted in the list.

### S3 · The code editor stays while the rows scroll

- Given: the query block of S1 with `Show code` clicked
- When: the person scrolls the rows to the end
- Then: the code editor and the block head stay where they are; only the rows moved.

### S4 · Document, Runs and History keep the head

- Given: the same analysis
- When: the person opens Document and scrolls to the end of the reading column; then Runs and History
- Then: in every view the head, the views line and the parameters stay in place; what scrolls is the reading column (Document) or the list and the detail (Runs, History); the page has no vertical scrollbar.

### S5 · Sources keeps its head too

- Given: http://localhost:5194/sources with a source selected
- When: the person scrolls the detail
- Then: the page head and the source list stay; the detail's header stays at its top while its body scrolls.

### S6 · The dock keeps its own scroll

- Given: the Assistant dock open with a Conversation longer than the window
- When: the person scrolls inside the dock
- Then: only the dock's body moves; the page and its topbar do not.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ui-list-detail-scroll` | M | none | `ListDetail` owns the vertical scroll; `Table` can be a scroll region with a sticky header |
| `02-web-frame-height` | M | `02-frame-scroll/01-ui-list-detail-scroll` | The Shell gives the height; analysis scaffold, block detail and Document use it |
