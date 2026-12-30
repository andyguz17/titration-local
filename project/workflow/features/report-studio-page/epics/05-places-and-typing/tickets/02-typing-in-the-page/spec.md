# Ticket 02 · Typing in the page

Feature: `report-studio-page` · Epic: `05-places-and-typing` · Size: M · Depends on: `05-places-and-typing/01-place-and-typed-components`, `03-report-content-blocks/03-endpoints`, `03-report-content-blocks/04-places-in-new-report`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` (decisions 1 to 3; settled by logic 1, 2, 4, 7, 8, 16 to 19; "Contracts fixed here") and `docs/modules/03-report/report-studio-page/brief.md` (Behaviour, S2, S3, Acceptance)
- `apps/web/README.md` (pages never call HTTP, stores do; `shell/boundary.test.ts`)
- Boards: `docs/modules/03-report/report-studio-page/reference/Report-Parts.png`, `Report-Text.png`; `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/proposal/Text-A-Typed.png`
- The report page as it stands: `apps/web/src/pages/conversation/ReportPanel.tsx`, `ReportPaper.tsx`, `ReportVersionView.tsx`, `ReportFigure.tsx`, `reportPage.ts`, `ArtifactVersionLine.tsx`, `shownReportVersion.ts`, `useReadReportAfterTurn.ts`, `analysisStatus.ts`
- The error line a change by hand reuses: `apps/web/src/pages/conversation/AnalysisVersionView.tsx` (`SeenFailure`: what the artifact panel shows when a version of an analysis cannot be kept, and where the version line carries it)
- Stores and service: `apps/web/src/stores/page-report.ts`, `page-report-version.ts`, `page-report-version-list.ts` and their tests; `apps/web/src/services/page-reports/index.ts` (the function for WriteReportBlockText that `03-report-content-blocks/03-endpoints` added)
- The parts of ticket 01 in `packages/ui/src/components/document-view/`; the version line `packages/ui/src/components/version-list/version-line.tsx`, `version-list.tsx`
- Tests that describe the panel today: `apps/web/src/shell/ConversationReportPanel.test.tsx`, `ConversationReportWorking.test.tsx`

## Requirement

On the newest version of a report open in the panel, the person writes text in the page with the parts of ticket 01, through the use case WriteReportBlockText.

1. What is drawn. A block of kind `place` is the place for text with its `sentence`. A block of kind `text` with `writtenBy: person` is the typed text with the tag `Typed by you`. A block of kind `text` with `writtenBy: assistant` is plain text of the page, no border and no tag.
2. Opening. Clicking a place, a typed text or an Assistant's text opens it for typing where it is. A place opens empty; a text opens holding what it says.
3. Leaving. When the person leaves the field, the web compares what is there with what the block held. Changed: one call of WriteReportBlockText (`PUT …/{reportId}/blocks/{blockId}/text` with `{ "text": "…" }`) and the page shows the block as the service answered it. Unchanged, or nothing typed in a place: no call, no version. Nothing is sent while the person types. Escape while typing leaves the field and discards what was typed since it was opened: the block shows as it was and there is no call and no version.
4. After a version. The version button, the list of versions and the page follow the new version without a reload. The version button and its row in the list read `Edited · <title>`, composed in the web from the version's `change.action` and `change.title`; the title is the block's (`Opening`, `For decision`, or the title the Assistant gave its text).
5. The Assistant's text edited by hand becomes the person's: after the version it shows the border and the tag `Typed by you`.
6. A typed text emptied in a place becomes the dashed line again, with its sentence, and that is one version (`Edited · <title>`). A text that did not come from a place, emptied, leaves the page, and that is one version (`Removed · <title>`). The web sends the empty text and shows what the service answers; it does not work out which of the two applies.
7. Numbers of the analysis. In the editing field of a text, a number linked to the analysis is one piece: the caret does not enter it and its characters cannot be changed; it can be deleted whole. A number left in place reads as the same linked number after the text is edited around it. A block of kind `part` (numbers, a chart, a table) never opens for typing.
8. Failure. A write the service refuses or does not answer: the page goes back to how it was before the person typed (the dashed line, or the earlier text), no version shows, and the error line of the artifact panel shows, saying the change was not kept.
9. A change made by hand leaves no line in the Conversation.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a new report, then the page shows the place `Write an opening here, or ask the Assistant to write it` under the "Prepared by" line and the place `Write what you want the committee to decide` before Source.
2. Given the person clicks a place and types, then while they type the report's version in the service does not change and no request to `…/blocks/…/text` is sent.
3. Given they leave the place with two sentences typed, then the page shows them where the dashed line was, inside the accent border with the tag `Typed by you`; the other blocks keep their order; the service has exactly one more version; the version button reads the new version and `Edited · Opening`; the Conversation has no new line.
4. Given they open a typed text and leave it unchanged, or open a place and leave it empty, then the service has no new version.
5. Given they open the typed text, add a sentence and leave, then there is exactly one more version, `Edited · Opening`.
6. Given they open the typed text, delete everything and leave, then the dashed line with its sentence is back and there is exactly one more version, `Edited · Opening`.
7. Given a text written by the Assistant (no border, no tag), when they click it, change it and leave, then it shows the border and the tag `Typed by you`, the service says `writtenBy: person` for that block, and the version button reads `Edited · <that block's title>`.
8. Given a part of the analysis on the page (numbers, a chart, a table), when they click it and type, then no field opens and the report has no new version.
9. Given the write fails, then the page is as it was before typing, the service has no new version, and one error line shows in the report panel.
10. Given the person types in a place or changes a text and presses Escape, then the field closes, the place or the text shows as it was before it was opened, and the service has no new version.
11. Given a text that holds a number linked to the analysis is open for typing, then the caret moves past the number in one step, typing does not change its characters, one Backspace or Delete beside it removes it whole, and a number left in place is the same link after leaving.

## Constraints

- Contract, quoted: "WriteReportBlockText: `PUT …/{reportId}/blocks/{blockId}/text` with `{ "text": "…" }` on a `place` or a `text` block. Next version, change `edited`, the block becomes `text` with `writtenBy: person`. Same text as stored, or empty on a place: 200 with the current version, no new version. Empty on a `text` block that came from a place: the block becomes that `place` again, next version, change `edited`. Empty on a `text` block that did not come from a place: the block is taken out, next version, change `removed`. On a `part` block: 409." and "Every change applies to the latest version of the report (no route carries a version). Success: 200 with the report as its GET returns it. Unknown report or block: 404."
- Contract, quoted: "A version of a report carries `madeBy` (the person's name, as today), `madeWith` (as today, plus the value `person` for a change made by hand in the page) and `change`, which is `null` on the first version and otherwise either `{ "sentence": "<the Assistant's words>" }` or `{ "action": "edited" | "moved" | "removed", "title": "<title of the block>" }`." The label of a version made by hand is composed from `change.action` and `change.title`, translated like any state label; nothing compares against a sentence. A version with `change.sentence` keeps showing that sentence.
- Exact copy: `Typed by you`; `Edited · <title>`; `Removed · <title>` for a text emptied that did not come from a place. The sentences and titles of the places come from the service, never from the web.
- Settled by logic 19, quoted: "A change by hand that cannot be kept reuses the error line the artifact panel already shows when a version of an analysis cannot be kept (same component and tone, saying the change was not kept); no new design (pending row 342)." The component is shared by both panels, not copied; the analysis's line reads as before.
- AGENTS.md rule 10: no Save or Cancel button, no toolbar, no modal, no popover; typed text is plain paragraphs; the title and the "Prepared by" line are not edited in the page.
- AGENTS.md rule 9: Assistant, Conversation; never "chat". Rule 20: tests that describe the earlier page change or go in this ticket.
- Pages never call HTTP: the write goes through a store of the report (`apps/web/src/stores/page-report*.ts`) and the service function; `shell/boundary.test.ts` stays green.
- No mocked data, no example data and no compared magic strings in product code.
- Skills and tool descriptions for the Assistant are written as capabilities, never as what it cannot do or what used to exist; never script how the Assistant answers. This ticket changes neither.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The parts themselves: ticket `01-place-and-typed-components`. The endpoint and the use case: epic `03-report-content-blocks`.
- The outline and the bar on a text, Move up, Move down, Take out, `Moved · <title>` and `Removed · <title>`: epic `06-block-under-pointer` (`02-move-and-take-out`). If that ticket has already built the composition of the label, this one uses it.
- Typing off on an earlier version and while the Assistant changes the report: `06-block-under-pointer/03-controls-off`.
- The Assistant writing a text at a place: epic `07-by-the-assistant`.
- Formatting, more places for text, editing the title in place, touch: pending rows 343 and 344.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included); `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` stay green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
