# Ticket 02 · Move and take out with the bar

Feature: `report-studio-page` · Epic: `06-block-under-pointer` · Size: M · Depends on: `06-block-under-pointer/01-block-bar-component`, `03-report-content-blocks/03-endpoints`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` (decisions 1 and 2; settled by logic 1, 3, 7, 9, 10, 19; "Contracts fixed here") and `docs/modules/03-report/report-studio-page/brief.md` (Behaviour, S5 to S7, Acceptance)
- `apps/web/README.md` (pages never call HTTP, stores do; `shell/boundary.test.ts`)
- Boards: `docs/modules/03-report/report-studio-page/reference/Report-Parts.png`; `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/proposal/Text-A-Typed.png`, `Text-A-Assistant.png`
- The report page as it stands: `apps/web/src/pages/conversation/ReportPanel.tsx`, `ReportPaper.tsx`, `ReportFigure.tsx`, `reportPage.ts`, `ReportVersionView.tsx` (`itemOf`: what a row of the list of versions says), `ArtifactVersionLine.tsx`, `shownReportVersion.ts`; `useVersionSentence.ts` is the analysis's and stays as it is
- The error line a change by hand reuses: `apps/web/src/pages/conversation/AnalysisVersionView.tsx` (`SeenFailure`: what the artifact panel shows when a version of an analysis cannot be kept, and where the version line carries it)
- Stores and service: `apps/web/src/stores/page-report.ts`, `page-report-version.ts`, `page-report-version-list.ts` and their tests; `apps/web/src/services/page-reports/index.ts` (the functions for MoveReportBlock and TakeOutReportBlock that `03-report-content-blocks/03-endpoints` added)
- The part of ticket 01 in `packages/ui/src/components/document-view/`; the version line `packages/ui/src/components/version-list/version-line.tsx`, `version-list.tsx`
- How a figure of the report is drawn inside the frame: `apps/web/src/artifact-frame/messages.ts`, `ReportFigure.tsx`
- Tests that describe the panel today: `apps/web/src/shell/ConversationReportPanel.test.tsx`

## Requirement

On the newest version of a report open in the panel, every block of kind `part` and of kind `text` is drawn inside the block of ticket 01, and its three buttons are the use cases MoveReportBlock and TakeOutReportBlock.

1. The label of the bar. On a `part`: `From the analysis`. On a `text` with `writtenBy: assistant`: `Written by the Assistant`. On a `text` with `writtenBy: person`: none (its tag `Typed by you` says whose it is). A block of kind `place` has no bar at all and is not drawn inside the block with the bar; it changes position only when a neighbour moves across it.
2. Pointing at a part works over the whole part, the frame that draws a chart, a table or numbers included: the outline and the bar show while the pointer is over it and can be reached and pressed.
3. `Move up` and `Move down`: one call of MoveReportBlock (`POST …/{reportId}/blocks/{blockId}/move` with `{ "direction": "up" | "down" }`); the block changes place with its neighbour in the report's list of blocks and nothing else on the page changes.
4. `Take out of the report`: one call of TakeOutReportBlock (`DELETE …/{reportId}/blocks/{blockId}`); the block is no longer on the page. Taking out a text that came from a place (typed there, or written there by the Assistant) brings that place back in its position, with its dashed line and its sentence: one version, `Removed · <title>`. The web shows what the service answers; it does not work out whether a place comes back. The analysis is not touched. The last part of the analysis can be taken out; a report with text only stays a valid page.
5. Each press is one version at once. The version button, the list of versions and the page follow it without a reload. A change made by hand leaves no line in the Conversation.
6. The version label. For a version whose `change` carries `action` and `title`, the version button and its row in the list read `Edited · <title>`, `Moved · <title>` or `Removed · <title>`, composed in the web from those two fields, the action translated like any state label. For a version whose `change` carries `sentence`, they show that sentence as today.
7. The ends. On the first block of the report's list `Move up` is shown off; on the last block `Move down` is shown off. A button shown off sends nothing.
8. The bar shows on keyboard focus too, and the three buttons are reachable and pressable with the keyboard.
9. Failure. A move or a take-out the service refuses or does not answer: the page goes back to how it was, no version shows, and the error line of the artifact panel shows, saying the change was not kept.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the pointer over a part of the analysis, then it shows the outline and the bar `From the analysis` with `Move up`, `Move down`, `Take out of the report`; exactly one bar is on the page; with the pointer away from every block there is none.
2. Given the pointer over a text typed by the person, then the bar holds the three buttons and no label; over a text by the Assistant it reads `Written by the Assistant`.
3. Given `Move up` is pressed on a block, then in the service that block and the one above it have changed places and every other block is where it was; there is exactly one more version, whose `change` is `{"action":"moved","title":"<title of the block>"}`; the version button reads `Moved · <title>`; the Conversation has no new line.
4. Given `Take out of the report` is pressed on a block, then the page and the service no longer hold it; there is exactly one more version, shown as `Removed · <title>`; the analysis is on the same version as before.
5. Given the first block of the report's list, then its `Move up` is off and pressing it makes no version; given the last block, the same for `Move down`.
6. Given the list of versions is open, then each version made by hand reads its composed label and each version made by the Assistant reads the Assistant's sentence.
7. Given the move or the take-out fails, then the page is as it was, the service has no new version, and one error line shows in the report panel.
8. Given `Take out of the report` is pressed on a text that came from a place (typed there, or written there by the Assistant), then the dashed line of that place is back at the text's position with its sentence, the service holds a `place` there, and there is exactly one more version, shown as `Removed · <title>`.
9. Given a place for text, then pointing at it or focusing it shows no bar.

## Constraints

- Contracts, quoted: "MoveReportBlock: `POST …/{reportId}/blocks/{blockId}/move` with `{ "direction": "up" | "down" }`. Next version, change `moved`. First block up or last block down: 409, no version." "TakeOutReportBlock: `DELETE …/{reportId}/blocks/{blockId}`. Next version, change `removed`. A `place` cannot be taken out: 409." "Every change applies to the latest version of the report (no route carries a version). Success: 200 with the report as its GET returns it. Unknown report or block: 404."
- Contract, quoted: "A version of a report carries `madeBy` (the person's name, as today), `madeWith` (as today, plus the value `person` for a change made by hand in the page) and `change`, which is `null` on the first version and otherwise either `{ "sentence": "<the Assistant's words>" }` or `{ "action": "edited" | "moved" | "removed", "title": "<title of the block>" }`." Decision 1: "The version stores data, not a sentence … The web composes the label". No comparison against sentences anywhere; the three actions are a closed set.
- Exact copy: `From the analysis`, `Written by the Assistant`, `Move up`, `Move down`, `Take out of the report`, `Edited · <title>`, `Moved · <title>`, `Removed · <title>`.
- Settled by logic 19, quoted: "A change by hand that cannot be kept reuses the error line the artifact panel already shows when a version of an analysis cannot be kept (same component and tone, saying the change was not kept); no new design (pending row 342)." The component is shared by both panels, not copied; the analysis's line reads as before.
- Contract, quoted: "A `place` has no bar: MoveReportBlock on a `place` is 409 (it changes position only when a neighbour moves across it). Taking out a `text` block that came from a place (typed there or written there by the Assistant) brings that `place` back in its position: next version, change `removed`."
- AGENTS.md rule 10: no confirmation, no modal, no popover, no undo toast, no tick or checkbox on a block, no drag. Rule 9: Assistant, Conversation; never "chat". Rule 20: tests that describe the earlier page or the earlier version sentence change or go in this ticket.
- The analysis's version line and its sentences (`useVersionSentence.ts`, `AnalysisVersionLine.tsx`) behave exactly as before.
- Pages never call HTTP: the calls go through a store of the report (`apps/web/src/stores/page-report*.ts`) and the service functions; `shell/boundary.test.ts` stays green.
- No mocked data, no example data and no compared magic strings in product code.
- Skills and tool descriptions for the Assistant are written as capabilities, never as what it cannot do or what used to exist; never script how the Assistant answers. This ticket changes neither.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The part with the bar: ticket `01-block-bar-component`. The use cases and endpoints: epic `03-report-content-blocks`.
- Controls off on an earlier version and while the Assistant changes the report: ticket `03-controls-off`.
- Typing and `Edited · <title>` being produced: `05-places-and-typing/02-typing-in-the-page` (the label's composition covers `edited` here or there, whichever ticket runs first; it exists once).
- Move, take out and put back by asking: epic `07-by-the-assistant`.
- The + between blocks and putting a part back with it: `report-studio-add-part`. Touch: pending row 343.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included); `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` stay green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
