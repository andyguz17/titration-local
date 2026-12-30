# Ticket 02 · What is seen after Add

Feature: `analysis-preview-in-conversation` · Epic: `03-add-and-take-out` · Size: M · Depends on: `01-what-you-did-and-what-changed/03-analysis-and-report-lines`, `02-preview-in-the-answer/03-discard`, `03-add-and-take-out/01-add-makes-the-next-version`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/analysis-add-from-preview/brief.md`, "After the add (A16)"; `docs/design/mockups/conversation-first/project/Proposed-Kept-A.dc.html`
- `apps/web/src/pages/conversation/AnalysisVersionLine.tsx`, `AnalysisPanel.tsx`; `packages/ui/src/page/new-mark.tsx`

## Requirement

Add to analysis, on a waiting preview:

- The button is busy until it ends and the other controls of that preview are off; other previews stay usable.
- It ends with the latest version open on the right, also when an earlier one was open, scrolled to the part, which carries the mark of what is new.
- The box leaves the answer, whose words stay. After the last turn there was when it was pressed: the tag `You added the table to the analysis` (`chart`, `number`), then a list with two lines: `Table **<name>** added at the end · Take it out` and `Version N`.
- If it fails, the person is told with the product's notice, `The part could not be added to the analysis. Try again.`, and the preview stays as it was.
- The line under the composer follows "Settled by logic" 13.

## Acceptance

1. The page shows Version 2, the sentence of the add, "1 new in this version" and the part at the end with "New in version 2".
2. The conversation shows the tag and the two lines, and the box is gone.
3. Pressing fast twice makes one version.
4. With two previews, adding one leaves the other with its three controls.
5. After a reload everything reads the same.

## Constraints

- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- The motion (epic 04): here the part simply appears
- What Take it out does (ticket 04)

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
