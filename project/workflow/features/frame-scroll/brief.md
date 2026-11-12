# Frame scroll

Slug: `frame-scroll` · Created: 2026-11-05 · Branch: `feat/frame-scroll` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/frame-scroll`

## Request

`github issues: 114, 105, 37`

- #114 (Andy, 2026-11-05): "Shell: a long block result scrolls the whole page; only the content container should scroll, the head and the lists stay." A query block with a long result (79 rows is enough) makes the whole page scroll: the analysis head, the views line, the parameters, the block list and the block head leave the screen; only the rows remain. Wanted: the page frame stays, the block list scrolls on its own, the block head stays and the output scrolls in its own container with sticky column headers, the Assistant dock keeps its own scroll, and `ListDetail` is the place to fix it for every list-and-detail page.
- #105 (2026-11-04): "Analysis query block results can freeze the UI: up to 100,000 rows rendered without virtualization." The service keeps up to `AnalysisRuns__MaxOutputRows` rows (default 100,000) and the web renders every row as a plain table row. Done when a block that returns the maximum keeps the page responsive and the screen says how many rows exist.
- #37 (Andy, 2026-10-25): "Conversation does not scroll to the newest message and the page scrolls behind the dock." The dock stays where it was when a new message arrives; two scrollbars; scrolling the outer one hides the Shell head. Expected: the Conversation follows the newest message unless the person scrolled up on purpose; the page never scrolls as a whole.

## Understanding

When this is done, nothing but the long content moves. The topbar stays; inside an analysis the head, the views line and the parameters stay in all four views; the block list and the block detail scroll each on its own, the block head and its code stay while the rows scroll under a sticky column header. A query block with thousands of rows no longer freezes the page: only the rows in view are drawn, every row is reachable by scrolling, and the data line reads `3,917 rows`. The Assistant Conversation follows the answer while it streams, pauses when the person scrolls up, and never moves the page behind it.

## Scope

In:
- The frame owns the scroll: topbar and notice bar fixed; a plain page scrolls as a whole below them; a list-and-detail page keeps its head, the list scrolls on its own, the detail keeps its header at the top and previous/next at the foot while the rest scrolls. Applies to every `ListDetail` page (Analyses, Sources, Transforms, Runs, History, Publish, New analysis, New source, New transform).
- Inside an analysis the head, the views line and the parameters stay in Editor, Document, Runs and History.
- In a block detail the head, the code (when shown) and the failure notice stay; only the output scrolls; the table's column headers stick to the top of the scrolling region; the data line stays visible under it; previous/next stays at the foot.
- Result tables (Editor, Document, Runs detail, view sample rows) draw only the rows in view plus a margin; all rows reachable by scrolling; horizontal overflow of wide tables keeps working.
- The Conversation follows the newest text while the person is at the bottom; scrolling up pauses, returning to the bottom resumes; sending a message goes to the end; scrolling the dock never moves the page.
- Decision log rows in the Shell and Analysis briefs (rule 10; nothing changes look, so no canvas).

Out:
- Serving rows in windows from the service: #116 (opened in this briefing). The browser still receives the whole stored table.
- The stored cap of 100,000 rows (`AnalysisRuns__MaxOutputRows`) and its completeness against HFS (ADR 0014): unchanged.
- Paging controls, a "Go to the end" button in the dock, any new control: none is drawn.
- Pending row 66 (a result too large for the Assistant): stays open.
- Horizontal scroll behaviour of wide tables: stays as today.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | How is a long query block result shown? | Virtualized table: only the rows in view are drawn, every row reachable by scrolling, no visible cap, data line `3,917 rows`. Server unchanged. | No magic number the person sees; paging would need undrawn controls; the stored cap already exists. The transfer of the whole JSON is tracked in #116. |
| 2 | Does the fixed head apply to all four views of an analysis? | Yes: Editor, Document, Runs and History. | Behaviour must not jump between tabs of the same page. |
| 3 | How does the Conversation follow new text? | Follows while the person is at the bottom; scrolling up pauses; returning to the bottom resumes; sending a message always goes to the end; no new control. | Always following makes rereading impossible; a button is undrawn. |
| 4 | What stays fixed inside a block detail? | The block head, the code editor when shown and the failure notice stay; only the output scrolls; previous/next stays at the foot. | Edit the query and read the result without losing the commands; the editor keeps its own height and scroll. |
| 5 | Does anything need a proposal canvas? | No: only which container scrolls changes; the sticky column header and the data line look as today. Decision log rows only (#114 says so). | Rule 10 and refine-canvas apply to looks; nothing new is drawn. |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design/modules/00-shell/brief.md`, `docs/design/modules/02-analysis/brief.md` | Decision log rows for the scroll rule, the Conversation follow, the fixed head and the virtualized table | `.agents/skills/design-brief/SKILL.md` (Decision log format), AGENTS.md rules 3, 4, 10 |
| `packages/ui` (`ListDetail`, `Table`, `AssistantPanel`) | `ListDetail` owns the vertical scroll; `Table` header sticks and rows virtualize | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `packages/ui/src/components/list-detail/list-detail.tsx`, `packages/ui/src/components/table/table.tsx`, `packages/ui/src/components/assistant-panel/assistant-panel.tsx` |
| `apps/web` (Shell, analysis scaffold, block detail, block output, dock) | The frame gives the height; the block output scrolls; the Conversation follows | `apps/web/README.md`, `apps/web/src/shell/Shell.tsx`, `apps/web/src/pages/analyses/AnalysisScaffold.tsx`, `BlockDetail.tsx`, `BlockOutputView.tsx`, `apps/web/src/shell/AssistantConversation.tsx` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-decision-log` | The four decisions are written in the Shell and Analysis briefs before anything is built | 1 |
| `02-frame-scroll` | Only the long content scrolls: frame, list-and-detail, analysis head, block detail, sticky column headers | 2 |
| `03-rows-virtualized` | A query block with thousands of rows keeps the page responsive; the data line reads `N rows` | 2 |
| `04-conversation-follows` | The Conversation follows the newest text and never moves the page | 1 |

## Design gaps recorded

None added to `docs/design/05-pending.md`. The decisions go to the Decision logs (epic 01). Follow-up outside design: #116 (rows served in windows).

## Open questions

None. The briefing does not end with open questions.
