# Ticket 02 · The Report pages and the report as context

Feature: `report-assistant` · Epic: `02-assistant-knows-the-report` · Size: M · Depends on: `02-assistant-knows-the-report/01-report-queries-as-tools`

## Read first

- `docs/modules/03-report/report-assistant/brief.md` (the feature brief; its decisions bind this ticket)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 15)
- `.agents/skills/ui/SKILL.md`
- `.agents/skills/backend/SKILL.md`
- `docs/design/modules/03-report/brief.md` (v4): "Agent interactions"
- `docs/decisions/0018-*.md` (page kinds, the context block, sources), `docs/decisions/0020-*.md` (D2 knowledge in `.agent` files)
- `services/assistant/README.md`, `services/assistant/.agent/README.md`, `services/assistant/.agent/skills/pages/page-analysis-editor/SKILL.md` and `page-analysis-document/SKILL.md` (the guides to mirror), `services/assistant/src/conversation/catalog-command.ts` (`PAGE_KINDS`), `infrastructure/skill-library.ts`, the migrations that seed commands (`0005_commands.sql`, `0010_analysis_starters.sql`)
- `apps/web/src/shell/pageKind.ts`, `currentPage.ts`, `AssistantComposer.tsx`, `apps/web/src/pages/reports/ReportHead.tsx`, `ReportsLanding.tsx`
- Tests to mirror: `services/assistant/src/conversation/catalog-command.spec.ts`, `agent-knowledge-files.spec.ts`, `knowledge-index.spec.ts`; `apps/web/src/pages/analyses/AnalysisAsk.test.tsx`

## Requirement

The Assistant knows where the person is in Report. The Editor and the Document of a report are their own page kinds, `report-editor` and `report-document`; the library and New report keep `reports`. On a report the page context names the report as its item, so the context chip shows the report's title. Each kind has its page guide in `services/assistant/.agent/skills/pages/`, written like the Analysis guides: what the page is, what the person can do there by hand, which tools read it (the three Report tools, the run tool for the rows of a table), that every answer about its numbers ends with its sources, and the rule of the run: only what the run of this report offers can be placed; when the person asks for anything else the Assistant says, in these words, that it is "not an output of this run" and offers "Open the analysis" (it navigates there when the person agrees). The commands and starters the `reports` kind had are also offered on the two new kinds.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `GET /catalog?page=report-editor` and `GET /catalog?page=report-document` answer 200 with the commands by policy; an unknown kind still answers its error.
2. `GET /capabilities` lists the skills `page-reports`, `page-report-editor` and `page-report-document`.
3. Given a report in the Editor or in the Document, when the person presses Ask, then the context chip of the composer shows the report's title; on the library it shows the page.
4. Given the Conversation on a report, when the person asks which outputs the run offers, then the answer names outputs of the run and a sources line follows it.
5. Given the Conversation on a report, when the person asks for a number the run does not offer, then the answer contains "not an output of this run" and "Open the analysis", no Plan card appears and no section changes.

## Constraints

- Knowledge lives in the `.agent` Markdown files and the seeded commands, never as prompt text in TypeScript. The skill index and the knowledge tests stay green.
- The guides describe only what exists: no saving, no Add section, no comments.
- The page kinds are one list shared by the web and the service; adding a kind must not change what the Analysis kinds return.
- One standard with Analysis: reuse what Analysis already has (component, hook, tool shape, wording pattern); when it lives inside `pages/analyses`, move it to a shared place and keep Analysis working, never copy it.
- The Assistant gets nothing a person does not have: no endpoint, check or state that exists only for it.
- Vocabulary: Assistant, Conversation, Plan; never "chat". No protected health information, tool input, tool result or text in any log.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Tools that write (epic 03) and selection kinds (epic 04).
- A new agent: the one Assistant serves every page.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
