# Ticket 03 · A report piece draws its figures

Feature: `playbook-versions-and-fixes` · Epic: `04-studio-clarity` · Size: S · Depends on: `02-fixes/02-report-figure-block`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (Request, second item; Scope "A report piece in the studio draws its figures")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20) and `.agents/skills/ui/SKILL.md` (rows `FigureSlot`, `FigureSource`, `DocumentPaper`, `DocumentToWrite`, `RichText`)
- The board: `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/proposal/project/Report-Figure.dc.html` and its folded board in `docs/design/mockups/conversation-first/project/` (ticket `01-design/01-fold-boards` names it); beside it `docs/design/mockups/conversation-first/project/Studio-Report.dc.html`, the same piece before this change
- The report piece today: `apps/web/src/pages/conversation/ReportPiece.tsx` (a figure is only the sentence `The figure from the analysis <name>, with its data date.`), `apps/web/src/pages/conversation/reportSections.ts`
- The figure of the report artifact, to reuse: `apps/web/src/pages/conversation/ReportFigure.tsx` (`ReportFigure`, `renderReportFigure`, its waiting, failed and deleted looks), `apps/web/src/pages/conversation/reportPage.ts` (`figuresOf`), `apps/web/src/pages/conversation/ReportPaper.tsx` (how the artifact wires them into `RichText`)
- The strip and the piece address: `apps/web/src/pages/conversation/PlaybookPieces.tsx`, `apps/web/src/shell/useOpenPlaybook.ts`
- The paragraph "The pieces of a playbook" of `apps/web/README.md`

## Requirement

A report shown as a piece of the studio draws each figure of its text where the text places it, as the reader of the report will see it.

1. A figure part of a section shows the figure's title, then the figure itself, drawn by the same renderer the report artifact uses, from what the report read already answers for that figure (the block of the analysis page and the results kept with it).
2. Under each figure, the source line reads `From the analysis <analysis name> · preview with <Organization name> data`, in the place and look of the report's figure line. The analysis name is a link that shows that analysis as the piece of the studio (derived: the board draws the link, not where it goes).
3. The sentence `The figure from the analysis <name>, with its data date.` is no longer shown for a figure that is drawn.
4. Every other part stays as it is today: prose with its numbers and `Written by the Assistant from the analysis <name>`, prose without numbers and `Written by the Assistant`, a part left for the author as its marked slot with `Left empty for the author.`, and `Nothing is written yet.` for a report with no text.
5. While a figure is being drawn, when it cannot be drawn, when its analysis has no result yet and when its analysis was deleted, the piece shows exactly what the report artifact shows in that case; a figure line the report did not resolve draws nothing, as in the artifact.
6. The piece stays read-only and is read again when a turn that wrote the report ends, so a figure added in the turn shows without a reload.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A report piece whose text holds `::figure <block> · title "T"` for a block of its analysis shows the title T, the block drawn with its values (inside the figure's frame), and under it `From the analysis <analysis name> · preview with Northgate Health data`.
2. The raw line `::figure` and the sentence `The figure from the analysis` are not on screen.
3. A `::to-write "…"` part of the same report still shows as a slot with its text and `Left empty for the author.`; a paragraph with a number still shows the number and `Written by the Assistant from the analysis <analysis name>`.
4. Pressing the analysis name under the figure makes that analysis the selected piece of the strip.
5. The figure does not read `This piece could not be shown` for a block the analysis page holds.

## Constraints

- Reuse `ReportFigure` and `figuresOf`; no second figure renderer, no new read of the service, no change to the report's contract.
- The report artifact (`ReportPaper`, the Library's report) looks and reads exactly as before, including its own figure line with the version and the data date.
- Only `@helios/ui` parts and layout utilities in the web; tokens, not hex; no modal, no card.
- Vocabulary of rule 9 (`Organization`, `Assistant`); the source line is the board's.
- Rule 20: the tests of the report piece that assert the old figure sentence change with it; copy alone gets no new test.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Finding the block of a figure written as a conditional expression (`02-fixes/02-report-figure-block`).
- Versions of the pieces in the strip or in the lines (`04-draft-versions`, epic `05-playbook-versions`).
- Editing the report in the studio; the byline of the board (`Prepared by the person who makes it…`), which the piece does not draw today.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; `apps/web/README.md` says a report piece draws its figures.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
