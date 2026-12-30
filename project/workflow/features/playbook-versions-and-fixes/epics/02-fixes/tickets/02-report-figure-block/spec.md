# Ticket 02 · A figure whose block is a condition or a list

Feature: `playbook-versions-and-fixes` · Epic: `02-fixes` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` ("What was found": Report figure)
- `AGENTS.md` (rules 2, 11, 12, 13, 20), `.agents/skills/backend/SKILL.md`, `.agents/skills/ui/SKILL.md`
- `docs/decisions/` ADR 0035 (the page of an analysis is written by the Assistant and shown in the artifact frame)
- `services/titration/Titration.Application/Analyses/WritePage/PageBlocks.cs` (what a block is and the line it records), `PageDoor.cs`, `services/titration/Titration.Application/Reports/Pages/PageReportResolver.cs` (the block a figure names, sent with its line)
- `services/titration/Titration.Tests/Analyses/PageAnalysisDiffersTests.cs` (how the tests read the blocks of a written page and their lines)
- `apps/web/src/artifact-frame/frame/page-jsx.ts` (`showPieceAt`, `markLines`), `piece.tsx`, `page-view.tsx`, `piece.test.tsx`, `page-jsx.test.tsx`
- `apps/web/src/pages/conversation/ReportFigure.tsx` (the figure of a report: the block alone in the frame, "This piece could not be shown" when the frame fails)

## Requirement

A figure of a report is one block of the analysis page, shown alone. The service names the block by the line it starts on; the frame keeps the elements written on that line. They disagree when the block is an expression: for

```
{byDay.status === "ok" ? (
  <Part id="arrivals-by-test">…</Part>
) : null}
```

the service records the line of `{` and the element is on the next line, so the frame finds nothing and the report shows "This piece could not be shown". The same happens with `{rows.map((row) => (` followed by the element on a later line.

When the ticket is done:

1. A block written as a conditional expression (`cond ? (…) : null`, `cond && (…)`) whose element starts on a later line is found and drawn as a piece: exactly what the expression draws for the kept results, with no page title and no other block.
2. A block written as a list (`{rows.map(…)}`) is found and drawn as a piece with every element the list draws, in order, whichever line each is written on.
3. The line the service answers for a block and the place the frame looks for it agree for every kind of block `PageBlocks` knows: an element, a `Part`, a child of a grouping component, a plain element, an expression. Which side changes is the implementer's choice; both sides are tested against the same page sources.
4. The mark of a changed block (`markLines`) rests on the same agreement: a changed block written as a condition or a list is marked once, like any other.
5. A page that carries its own `<style>` element still styles its block when the block is shown as a piece: the styles of the page apply to the piece as they do in the whole page.
6. A line with no block, and a block whose expression draws nothing, still fail as today (the block is not in the page).

## Acceptance

1. Given the page source above written through the page door, when its blocks are read, then the block of the expression is listed once, and showing the page as a piece with the block the service answers draws the `Part` and nothing else of the page.
2. Given a page with `{rows.map((row) => (\n<Stat key={row.id} … />\n))}` as a block, when it is shown as a piece with the block the service answers, then every `Stat` is drawn.
3. Given a page whose `<style>` gives a class a rule and a block that uses the class, when the block is shown as a piece, then the frame's document holds that style and the block.
4. Given a version that changes only the text inside a conditional block, when the page is drawn with the blocks it differs in, then one mark is drawn, on that block.
5. A block that is a plain element or a `Part` on its own line is found and marked exactly as before, and its fingerprint does not change.
6. On the stack, a report made by the Assistant from an analysis with a chart shows its figure: no "This piece could not be shown", and the figure's frame is higher than 0.

## Constraints

- The fingerprint of a block does not change: reports name their figures by it.
- Tests on both sides use the same two page sources (the condition and the list), and the web test shows the piece with the line and order the service test asserts. Web tests in `apps/web/src/artifact-frame/frame/piece.test.tsx`; service tests in a class named `PageBlockLinesTests` in `services/titration/Titration.Tests/Analyses/`.
- The frame stays sandboxed as it is (`allow-scripts` only); nothing of the page's data, source or results is logged.
- No change to the copy of the figure or of its fallback.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rewriting the block lines kept for versions written before this change, and any migration.
- The report piece in the playbook studio (`04-studio-clarity/03-report-piece-figures`).
- What the Assistant is told about writing pages (its skills), the kit's parts, the report text format.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `test`, `pnpm --filter @titration/titration check` and `test` are green.
- No dead code, no commented-out code, no TODOs; the comments at the top of `page-jsx.ts`, `piece.tsx` and `PageBlocks.cs` tell the rule as it now is.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
