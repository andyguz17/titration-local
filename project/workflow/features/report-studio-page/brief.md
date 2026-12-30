# Report studio: the page edited in place

Slug: `report-studio-page` · Created: 2026-12-15 · Branch: `feat/report-studio-page` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/report-studio-page` · Slot: 8

## Request

`/analyze report-studio-page` — the feature brief `docs/modules/03-report/report-studio-page/brief.md`. Added by the owner during the briefing (2026-12-15): include issue #603 as the first epic. Every part of an analysis carries an id and a title a person can read, and the report recognises a part by that id, not by the fingerprint of its code. Moving, taking out and the label "Removed · <title of the block>" depend on it. Seen live in #613: a chart drawn with the page's own HTML became three blocks (title, bars, labels), so taking it out would take out one piece only. A chart has to be one part. Issue #603 still says tables go in only when asked for; that no longer holds since #613.

## Understanding

A report open beside the conversation becomes a page the person works on directly. They type in the dashed places left for text, point at a chart, a table or a text to move it up, down or out of the report, and can ask the Assistant for the same. Every change, by hand or by the Assistant, is the report's next version, and the version button says what changed. For this to work, each part of an analysis has a stable id and a readable title, and a chart is always one part.

## Starting point

Pull request #613 (a report starts with every part of its analysis) was merged on 2026-12-15 and the branch `feat/report-studio-page` starts from that `main` (`b8bbd6cec`). Epics 01 and 03 build on the files it changed (`PageBlock.cs`, `PageBlocks.cs`, `FirstReportText.cs`, `PageReportTools.cs`, the Npgsql reader and writer, `050_page_reports.sql`).

## Scope

In:
- Every part of an analysis page has an id, unique in the page, and a title; a page without them is refused; a chart is one part (issue #603)
- A report references the parts of its analysis by id and shows their titles
- The report's content as an ordered list of blocks: a part of the analysis, a text (by the person or by the Assistant), a place for text
- The label "Report studio" in the top bar, the page at 760 px centred, the panel scrolling inside, the composer's two lines
- Places for text, typing, "Typed by you", one version when the person leaves the place; editing typed text again; editing the Assistant's text by hand
- The block under the pointer: outline and bar, Move up, Move down, Take out of the report, on parts and on texts
- The same through the Assistant: move, take out, put back, write a text at a place
- The version label of a change made by hand: Edited, Moved or Removed and the block's title
- What the Assistant is told about the studio
- The boards, the module brief and the canvas with the three decisions of the briefing

Out:
- The + between blocks and its picker, and the kind a part declares for it: `report-studio-add-part`
- The notice of a newer analysis, Export PDF, comments: `report-newer-analysis`, `report-export-pdf`, `report-comments`
- Creating the report, its header and the Source block: `report-from-one-analysis` (built)
- Formatting of typed text, more places for text, editing the title in place, touch: pending rows 343 and 344
- Migrating stored pages or reports: everything stored is wiped on deploy; seeds and shipped playbook pages are fixed instead

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What the version button says for a change made by hand | The version stores data, not a sentence: the action (a closed set: edited, moved, removed) and the title of the block. The web composes the label "Edited · <title>", "Moved · <title>", "Removed · <title>". Versions made by the Assistant keep its own sentence | Owner: nothing hardcoded to match against; the label comes from what was modified |
| 2 | The bar on a text | Option A of the proposal canvas: a text is a block like any other. On the person's text the bar has the three buttons only (the tag "Typed by you" already says whose it is). On the Assistant's text the bar reads "Written by the Assistant" and the three buttons. A click on typed text opens it for typing again | Without a bar the person could not take out their own text by hand |
| 3 | Editing the Assistant's text by hand | A click opens it like typed text. When the person leaves it changed, it is one version ("Edited · <title>") and the block carries "Typed by you" from then on | What it says is the person's from that moment |
| 4 | Issue #603 as the first epic | Yes. Id and title on every part, a chart is one part, the report references by id. The sentence of #603 about tables going in only when asked is void | Owner, 2026-12-15; #613 |

Settled by logic (pending rows 342 to 345 where the boards do not draw it):

1. A change made by hand leaves no line in the conversation; the version button shows it.
2. Typed text is plain paragraphs.
3. Move up on the first block and Move down on the last are shown off (disabled), not absent.
4. The title and the "Prepared by" line are not edited in the page.
5. An earlier version of the report open: the page is read only, no bar, places for text do not take typing.
6. While the Assistant is changing the page the bar's buttons and the places for text are off.
7. A change by hand that cannot be kept: the page goes back to how it was and the report's existing error line shows.
8. Only the two drawn places for text exist (opening, decision). A typed text emptied in a place becomes the dashed line again (one version, "Edited · <title>").
9. The last part of the analysis can be taken out; a report with text only is valid.
10. The bar shows on keyboard focus too.
11. Source stays as it is, read only.
12. No migration of stored content.
13. Titles: `DataTable` has `title`; `Sentence`, `StatRow` and `Part` gain a required `title`; `id` becomes required on `Sentence`, `StatRow`, `DataTable` and `Part`. The title of a `Sentence`, a `StatRow` and a `Part` is a name, not drawn on the analysis page.
14. A block of the analysis page is a kit component at the first level. Markup of the page's own at the first level outside a `Part` is refused, so a chart cannot split. The kind of a block is the component used (text, numbers, table, part, control); nothing is worked out from markup. A block made only of controls never goes into a report.
14a. Details of item 14. A `style` element at the first level is allowed and is not a block. An expression at the first level is allowed when everything it can yield is a kit component with its id; markup of the page's own yielded outside a `Part` is refused. A `Stat` alone at the first level is a block of numbers: its `id` is required there and its `label` is its title. A control (`Select`, `PeriodPicker`, `Button`) at the first level needs its `id` and no title; it never goes into a report. The head of the page (the `AnalysisPage` title) is a block the kit names itself; the writer gives it no id or title and it never goes into a report. The wire names of `kind` stay the ones the code has (`head`, `part`, `number`, `table`, `control`) plus `text` for a `Sentence`. The route that marks a changed part as seen is keyed by the part's id. In a report the title of a part is data (the accessible name of the figure, the bar, the version label); the paper draws no heading of its own above a part.
14b. The `id` and `title` of a block at the first level are written as text in the page, so the server can read them; one written as an expression, or repeated by `.map`, is refused by the page check. No part is left out of a report in silence.
15. The fingerprint stays only to tell that a part changed between versions (the "New in version N" mark); identity is the id.
17. While typing, Escape leaves the field and discards what was typed since it was opened; no version.
18. In the editing field of a text, a number linked to the analysis is one piece: the caret does not enter it and its characters cannot be changed; it can be deleted whole.
19. A change by hand that cannot be kept reuses the error line the artifact panel already shows when a version of an analysis cannot be kept (same component and tone, saying the change was not kept); no new design (pending row 342).
16. A place for text has a title and a sentence, both part of the report's first content, written in one place on the server: "Opening" / "Write an opening here, or ask the Assistant to write it", "For decision" / "Write what you want the committee to decide". A text the Assistant writes carries a title the Assistant gives.

## Contracts fixed here (implementers do not choose them)

Report content, as returned by the report's GET and stored per version: `blocks`, an ordered array. Each block has `id` (unique in the report, stable across versions) and `kind`:

- `part`: `part` (the id of the part in the analysis), `title` (the part's title at the report's analysis version).
- `text`: `title`, `text` (plain paragraphs; numbers of the analysis appear only as references to it, as today), `writtenBy` (`person` or `assistant`).
- `place`: `title`, `sentence`.

A version of a report carries `madeBy` (the person's name, as today), `madeWith` (as today, plus the value `person` for a change made by hand in the page) and `change`, which is `null` on the first version and otherwise either `{ "sentence": "<the Assistant's words>" }` or `{ "action": "edited" | "moved" | "removed", "title": "<title of the block>" }`.

Use cases (names for the action catalog) and their HTTP shape, under the existing page-report route (`PageReportsEndpoints.cs`; keep its prefix, headers and error format):

- MoveReportBlock: `POST …/{reportId}/blocks/{blockId}/move` with `{ "direction": "up" | "down" }`. Next version, change `moved`. First block up or last block down: 409, no version.
- TakeOutReportBlock: `DELETE …/{reportId}/blocks/{blockId}`. Next version, change `removed`. A `place` cannot be taken out: 409.
- WriteReportBlockText: `PUT …/{reportId}/blocks/{blockId}/text` with `{ "text": "…" }` on a `place` or a `text` block. Next version, change `edited`, the block becomes `text` with `writtenBy: person`. Same text as stored, or empty on a place: 200 with the current version, no new version. Empty on a `text` block that came from a place: the block becomes that `place` again, next version, change `edited`. Empty on a `text` block that did not come from a place: the block is taken out, next version, change `removed`. On a `part` block: 409.
- Through the Assistant (MCP tools beside the existing `PageReportTools.cs`, named in its style): move a block, take a block out, put a part of the analysis into the report by its part id at a position, write a text at a place or over an Assistant's text (with a title). Each makes the next version with `madeWith: assistant` and the Assistant's sentence as the change. The whole-source write and the find-and-replace edit of today are replaced by these and by a write of the block list; no tool takes Markdown with `::figure` lines.
- A `place` has no bar: MoveReportBlock on a `place` is 409 (it changes position only when a neighbour moves across it). Taking out a `text` block that came from a place (typed there or written there by the Assistant) brings that `place` back in its position: next version, change `removed`.
- Every change applies to the latest version of the report (no route carries a version). Success: 200 with the report as its GET returns it. Unknown report or block: 404. A body that is not the shape above: 400. Error bodies follow the existing format of the route; their `code` strings are the implementer's.
- The whole-content write of today (`PUT …/text` and the `source` field) is replaced in ticket `03-report-content-blocks/01-block-model` by `PUT …/{reportId}/blocks` (the whole ordered list, used by the Assistant; next version, `madeWith: assistant`, change = its sentence), and the existing MCP write tool sends blocks from that ticket on; the find-and-replace edit tool is removed there. `source` leaves the report's DTO; Source shows the block list. The body of `PUT …/blocks` is `{ "blocks": [ … ], "change": "<sentence>" }`; a block that is new in the list comes without `id` and the server gives it one; a list that names a part the analysis does not have is refused with a 4xx and no version.

Source (the Visual | Source switch) shows the block list as the stored document; its exact text form is the implementer's (not product copy).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | Kit components gain required `id`/`title`; studio label, place for text, typed text, block with bar; page width | `.agents/skills/ui/SKILL.md`, ADR 0012, `packages/ui/schemas/page-scope.v1.json`, `packages/ui/src/page/`, `packages/ui/src/components/document-view/document-report.tsx`, `rich-text/`, `topbar/`, `version-list/` |
| `apps/web` | The report panel, the page, typing, the bar, the top bar label, the composer lines, the version label | `apps/web/src/pages/conversation/ReportPanel.tsx`, `ReportPaper.tsx`, `ReportFigure.tsx`, `ReportVersionView.tsx`, `composer-placeholder.ts`, `ConversationPage.tsx`, `apps/web/src/shell/AppTopbar.tsx`, `apps/web/src/stores/page-report*.ts`, `apps/web/src/services/page-reports/index.ts`, `apps/web/src/artifact-frame/messages.ts` |
| `services/titration` | Page check, blocks by id, report content as blocks, the three use cases, endpoints, persistence | `.agents/skills/backend/SKILL.md`, `Titration.Domain/Analyses/Pages/PageBlock.cs`, `Titration.Application/Analyses/WritePage/` (`PageBlocks.cs`, `PageDoor.cs`, `PageProblems`, `PageScope.cs`), `Titration.Infrastructure/CodeTools/Biome/page-rules.grit`, `Titration.Domain/Reports/Pages/`, `Titration.Application/Reports/`, `Titration.Api/Reports/PageReportsEndpoints.cs`, `Titration.Infrastructure/Reports/Pages/`, migrations `049`, `050` |
| `services/mcp` | Report tools by block; page refusal text | `services/mcp/Titration/PageReportTools.cs`, `PageAnalysisTools.cs`, `Titration.Mcp.Tests/PageReportToolTests.cs` |
| `services/assistant` | Skills that teach the page kit and the report; the studio in the turn context | ADR 0020, `services/assistant/.agent/skills/product/analysis-page/SKILL.md`, `product/report-from-analysis/SKILL.md`, `pages/page-report-*/`, `blocks/report-section/`, `src/conversation/turn-context.request.ts`, `agent-knowledge-files.spec.ts` |
| `docs/design` | Boards, module brief, canvas, pending rows | `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/modules/03-report/brief.md`, `docs/design/mockups/conversation-first/gen/after_demo/block4.py` |

Every ticket also reads: `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20), the feature brief `docs/modules/03-report/report-studio-page/brief.md`, and this file.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-parts-with-id-and-title` | Every part of an analysis has an id and a title, a chart is one part, a report references parts by id (#603) | 4 |
| `02-design-fold` | The three decisions drawn in the boards, the module brief and the canvas; the proposal canvas deleted | 1 |
| `03-report-content-blocks` | A report's content is an ordered list of blocks; move, take out and write text each make a version with its change | 4 |
| `04-studio-frame` | The label "Report studio", the page at 760 px scrolling inside, the composer's lines | 3 |
| `05-places-and-typing` | Places for text, typing, "Typed by you", editing again, editing the Assistant's text | 2 |
| `06-block-under-pointer` | Outline and bar, Move up, Move down, Take out, the version label, the off states | 3 |
| `07-by-the-assistant` | Move, take out, put back and write at a place by asking; the Assistant knows the studio | 2 |

## Ticket definitions

### 01-parts-with-id-and-title

- `01-kit-id-and-title` (M): `page-scope.v1.json` and the kit components require `id` on `Sentence`, `StatRow`, `DataTable`, `Part` and `title` on `Sentence`, `StatRow`, `Part`. The skill `product/analysis-page` teaches it as the way a page is written: every part has an id and a title a person reads; a chart is one `Part`. Every page source shipped in the repo (playbooks, fixtures, stories) follows it. Skills are written as if it had always been so (no "no longer", no history).
- `02-page-check-named-parts` (M): the server refuses (`page_rejected`, 422) a page with a first-level block that is not a kit component, a part without id or title, or an id used twice; each problem names the part and says what to do; the MCP tool result carries them to the Assistant. A page written as heading + bars + labels at the first level is refused; the same inside one `Part` is stored as one block.
- `03-blocks-by-id` (L): a block of an analysis is `{ id, title, kind, fingerprint, line, order }`; kind comes from the component; `KindOf` by elimination is gone; the analysis API and DTOs expose `id` and `title`; the web and the "New in version N" mark identify a part by id and use the fingerprint only to tell that it changed. A part whose text changed between two versions keeps its id and shows as changed, not as new + removed.
- `04-report-references-by-id` (M): a report references a part by its id; the figure shows the part's title; a report keeps showing a part after its text changes in the version the report is on; MCP `offers` lists parts as id + title + kind; the skill `product/report-from-analysis` speaks of parts by id and title.

### 02-design-fold

- `01-boards-and-brief` (S): with `refine-canvas` step 5 and `mockup-artboards`: boards for the bar on a text (the person's and the Assistant's, from `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/proposal/`), the version button with a label made by hand ("Removed · Share by service"), Move up off on the first block; `docs/design/modules/03-report/brief.md` updated in place with a Decision log row (decisions 1 to 3 above); the feature brief's Design gaps and Acceptance updated; `03-artifacts.md` version line; pending rows closed or narrowed. The orchestrator (not the implementer) publishes the canvas and deletes the proposal canvas "Report · proposal 2026-12-15 · the bar on a text" (slug `08033d69-eacb-41af-9cf1-4afc9ec06db0`) after this ticket's commit.

### 03-report-content-blocks

- `01-block-model` (L): the report's content is the ordered `blocks` of "Contracts fixed here", stored per version with `madeBy` and the structured `change`; GET returns it; the migration is edited in place (no legacy data); the web reads `blocks` and draws the page from them with no visual change; Source shows the block list.
- `02-change-use-cases` (M): MoveReportBlock, TakeOutReportBlock, WriteReportBlockText in the application layer with their rules and refusals, each one version, change as data. Taking a part out never touches the analysis.
- `03-endpoints` (M): the three HTTP endpoints, OpenAPI, the generated web client, the web service functions.
- `04-places-in-new-report` (S): a new report holds, in order: the place "Opening", every part of the analysis (as #613 composes them), the place "For decision"; Source block after, as built.

### 04-studio-frame

- `01-studio-label` (S): the label component in `packages/ui` (shared with the playbook studio's label) and "Report studio" after the conversation's title while a report is open on the right; gone when it closes.
- `02-page-width-and-scroll` (M): the page 760 px at most, centred; at 900 px of height the application does not grow, the report's panel scrolls inside with a thin scrollbar, the conversation scrolls on its own; top bar, report header, version line and composer stay.
- `03-composer-lines` (S): while a report is open the composer says "Say what the report should say, or what to add from the analysis" and the line under it "A report is made from one analysis. It changes only what the report shows, never the analysis."

### 05-places-and-typing

- `01-place-and-typed-components` (M): in `packages/ui`, with stories and tests: a place for text (full-width dashed line, pen icon, muted sentence, text cursor) and a typed text (1 px accent border, tag "Typed by you" on the border at the top right), both able to become an editing field in place.
- `02-typing-in-the-page` (M): clicking a place or a typed text or an Assistant's text opens it for typing; leaving it changed makes exactly one version (WriteReportBlockText) and the version button shows "Edited · <title>"; leaving it unchanged or empty-on-a-place makes none; the Assistant's text edited by hand becomes "Typed by you"; numbers of the analysis inside a text cannot be typed over; failure: the page as it was and the error line.

### 06-block-under-pointer

- `01-block-bar-component` (M): in `packages/ui`: a block with a 1 px accent outline and the bar above its top right corner under the pointer or keyboard focus: a label ("From the analysis", "Written by the Assistant", or none) and three icon buttons with tooltips Move up, Move down, Take out of the report; hairline border, 4 px corners, no shadow; only one block shows it.
- `02-move-and-take-out` (M): the bar wired on parts and texts; each press is one version at once; the version button shows "Moved · <title>" or "Removed · <title>"; Move up off on the first block, Move down off on the last; the version label for versions by hand is composed in the web from `change.action` and `change.title` (translated like any state label; no comparison against sentences).
- `03-controls-off` (S): an earlier version open: no bar, no typing; while the Assistant's turn is changing the report: buttons and places off; places for text never show a bar's Take out.

### 07-by-the-assistant

- `01-report-block-tools` (M): the MCP tools of "Contracts fixed here"; each change is a version with `madeWith: assistant` and its sentence; the conversation shows the line "Version N of the report"; a part taken out can be put back by asking.
- `02-studio-context-and-skill` (S): when a report is open the turn context and the report skills tell the Assistant what the studio is (the page as it prints, pointing at a block to move it or take it out, the places for text) and how to change the report by blocks. Written as capabilities, no negative history, no scripted answers.

## Validation notes for every ticket

- Slot 8: web `http://localhost:5974`, titration `http://localhost:5962`, assistant `http://localhost:3800`, HFS `http://localhost:5970`, MCP `http://localhost:5960`. Start: `python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-studio-page up`.
- No Titration seed data: a validation creates its analysis and report through the product (ask the Assistant in a new conversation for an analysis with a chart, a table and numbers, save it to the Library, Create report) and deletes its conversation at the end (`POST http://localhost:5974/api/assistant/conversations/delete`, body `{"ids":[…]}`, headers `X-Organization-Id: northgate-health`, `X-User-Id: maya`).
- The analysis page and the report figures are drawn inside the iframe `artifact-frame.html`; read them through `frameLocator`.
- Never fix how the Assistant words things; check tools' effects (the page, the version), not sentences of its answers.
- Steps hold on the finished feature. No watch mode, one `browser_evaluate` per timed step, local-zone times.
- Component tickets (`packages/ui`) and the design ticket are offline: "No server is needed", unit and story commands, greps.

## Design gaps recorded

Rows 342, 343, 344 and 345 of `docs/design/05-pending.md` (commit `e779aeff4` on `feat/report-studio-page`). Decisions 1 to 3 are folded into the boards by epic 02, not left as rows.

## Open questions

None. The briefing does not end with open questions.
