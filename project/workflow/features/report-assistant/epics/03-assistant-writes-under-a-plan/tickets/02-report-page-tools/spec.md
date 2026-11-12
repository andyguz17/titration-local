# Ticket 02 · The page tools of a report

Feature: `report-assistant` · Epic: `03-assistant-writes-under-a-plan` · Size: M · Depends on: `01-unsaved-changes/01-no-automatic-save`, `02-assistant-knows-the-report/02-report-pages-and-context`

## Read first

- `docs/modules/03-report/report-assistant/brief.md` (the feature brief; its decisions bind this ticket)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 15)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0020-*.md` (D6 client tools by pause and resume), `docs/decisions/0018-*.md` (client tools; inputs and results stored with the turn, never logged)
- `apps/web/src/shell/clientTools.ts` (the registry), `shellClientTools.ts`, `useShellClientTools.ts`
- `apps/web/src/pages/analyses/useAnalysisClientTools.ts`, `analysis-tools.ts` (`read_analysis`, `select_block`, `set_block_code`, `describeAnalysis`), `AnalysisScaffold.tsx` (where they are registered), `apps/web/src/stores/assistant.writes.ts`
- `apps/web/src/pages/reports/ReportScaffold.tsx`, `apps/web/src/stores/reports.ts` (`changeText`, `loadRunOffer`), `services/titration/Titration.Domain/Reports/SectionSource.cs` (the tokens: `{{output.field}}`, `::table output`, `::figure output`)
- Test to mirror: `apps/web/src/pages/analyses/AnalysisClientTools.test.tsx`

## Requirement

While a report is open, in the Editor or in the Document, the page offers the Assistant the tools a person has there, registered the way Analysis registers its own. `read_report` returns the report as the page holds it: title, status, the analysis, version and run its numbers come from, every section (id, number, title, kind, state, its text in the Source form with unsaved text included) and what the run offers (numbers with ref, title and value; tables with ref, title and rows; figures with ref and title). `select_section` opens the Editor on a section. `set_section_text` replaces the text of a section with text in the Source form, through the same path as typing in Source: the section shows it, its head reads "Unsaved changes", nothing is saved, and the result returns the text the section had before. It refuses, writing nothing and naming them, refs the run does not offer (the rule the service applies when a section is saved), a section that does not exist and the Sources appendix, which Titration writes. The page also describes itself for `describe_page`. `set_section_text` is a changing tool: it runs only inside an approved Plan or after the one confirmation, by the Plan gate that exists.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given unsaved text in a section, when the Assistant is asked to quote that section, then its answer holds the unsaved text.
2. Given an approved Plan or a confirmed request, when the Assistant sets the text of a section, then the section shows the text with its placed numbers, the head reads "Unsaved changes" and the browser sends no `PUT` to `/sections/`.
3. Given a request to write before any confirmation, then nothing changes in the page until the person approves.
4. Given text with a ref the run does not offer, then the tool refuses and the section keeps its text.
5. The tools are offered only on the Editor and the Document of a report; on the library and on Analysis pages they are absent.

## Constraints

- Same shape, naming pattern and registration as the Analysis page tools; one test file `apps/web/src/pages/reports/ReportClientTools.test.tsx` covers them.
- The tools act on the page's own state; they call no endpoint a person's typing does not call.
- One standard with Analysis: reuse what Analysis already has (component, hook, tool shape, wording pattern); when it lives inside `pages/analyses`, move it to a shared place and keep Analysis working, never copy it.
- The Assistant gets nothing a person does not have: no endpoint, check or state that exists only for it.
- Vocabulary: Assistant, Conversation, Plan; never "chat". No protected health information, tool input, tool result or text in any log.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A tool that saves (issue #210) or adds a section (issue #209).
- The Draft with assistant button and the "Writing" row (ticket `03-draft-with-assistant`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
