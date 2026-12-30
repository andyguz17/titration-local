# Ticket 03 · Where the controls are off

Feature: `report-studio-page` · Epic: `06-block-under-pointer` · Size: S · Depends on: `06-block-under-pointer/02-move-and-take-out`, `05-places-and-typing/02-typing-in-the-page`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` (settled by logic 5, 6, 8, 11; "Contracts fixed here") and `docs/modules/03-report/report-studio-page/brief.md` (States, Acceptance)
- `docs/design/05-pending.md`, row 342 (the three states built by logic)
- `apps/web/README.md`
- The report page: `apps/web/src/pages/conversation/ReportPanel.tsx` (the status of the report: `reportStatusOf`), `analysisStatus.ts` (`being-made`, `updating`), `ReportVersionView.tsx` (the newest version or an earlier one as kept: `asKept`), `ReportPaper.tsx`, `shownReportVersion.ts`, `ArtifactPanelParts.tsx` (`ArtifactWorkStatus`)
- The parts of `05-places-and-typing/01-place-and-typed-components` and `06-block-under-pointer/01-block-bar-component` in `packages/ui/src/components/document-view/` (their off forms)
- Tests: `apps/web/src/shell/ConversationReportPanel.test.tsx`, `ConversationReportWorking.test.tsx`

## Requirement

The studio's controls apply only to the newest version of a report while nobody else is changing it.

1. An earlier version of the report open: the page is read only. No block shows an outline or a bar, under the pointer or on keyboard focus. Places for text show their dashed line and their sentence and do not take typing; typed texts and the Assistant's texts read as they are (the tag `Typed by you` stays) and do not open. Back on the newest version everything works again.
2. While the Assistant's turn is changing the report (the header of the report says `Being made` or `Updating`): the bar still shows under the pointer, with its three buttons shown off; places for text, typed texts and the Assistant's texts do not open for typing. When the turn ends the buttons and the places work again without a reload.
3. A place for text never offers `Take out of the report`: no bar with that button shows on it, under the pointer or on focus, on any version.
4. Source (the Visual | Source switch) stays as it is, read only, on every version.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given an earlier version of the report open, when the person points at a part or a text or focuses it, then no outline and no button named `Move up`, `Move down` or `Take out of the report` shows.
2. Given an earlier version open, when the person clicks a place for text or a text and types, then no field opens, the page does not change and the report has no new version.
3. Given the person goes back to the newest version, then pointing at a part shows the bar with its buttons on, and a place opens for typing.
4. Given the Assistant is changing the report (the header says `Updating`), when the person points at a block, then the three buttons are shown off and a press makes no version; when they click a place for text, then no field opens.
5. Given the Assistant's turn has ended, then the buttons are on again and a place opens for typing, without a reload.
6. Given a place for text on the newest version, when the person points at it or focuses it, then no button named `Take out of the report` shows.

## Constraints

- Settled by logic, quoted: "An earlier version of the report open: the page is read only, no bar, places for text do not take typing." "While the Assistant is changing the page the bar's buttons and the places for text are off." Contract, quoted: "A `place` cannot be taken out: 409."
- What "the Assistant is changing the report" means is what the report's header already shows as `Being made` or `Updating` (`reportStatusOf`); this ticket adds no second notion of it and no new copy.
- AGENTS.md rule 10: no new message, tooltip text, banner or lock icon explains why a control is off; off is the library's off form. Rule 9: Assistant, Conversation; never "chat". Rule 20.
- The off forms come from the parts in `packages/ui`; the app does not restyle them.
- No mocked data, no example data and no compared magic strings in product code.
- Skills and tool descriptions for the Assistant are written as capabilities, never as what it cannot do or what used to exist; never script how the Assistant answers. This ticket changes neither.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Move up off on the first block and Move down off on the last: ticket `02-move-and-take-out`.
- The failure form of a change by hand: `02-move-and-take-out` and `05-places-and-typing/02-typing-in-the-page`.
- The refusals of the service (409 on a place): epic `03-report-content-blocks`.
- Boards for these three states: pending row 342 stays open for them.
- Permission-limited reading (pending row 234), touch (row 343).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included); `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` stay green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
