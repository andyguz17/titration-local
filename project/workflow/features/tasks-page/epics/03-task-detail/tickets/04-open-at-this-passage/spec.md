# Ticket 04 · A report opens at the section named in the link

Feature: `tasks-page` · Epic: `03-task-detail` · Size: M · Depends on: `03-task-detail/03-where-it-comes-from`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-page` (branch `feat/tasks-page`). Paths below are relative to it.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/07-tasks/tasks-page/brief.md` (scenario S3)
- `docs/design/05-pending.md` row 241
- `apps/web/README.md`
- `apps/web/src/pages/reports/` (`ReportDefaultPage`, `ReportEditor.tsx` and its `?section=`, the Document page)
- `apps/web/src/shell/href.ts`, `apps/web/src/shell/router.tsx`
- `apps/web/src/pages/analyses/AnalysisPage.tsx` (`?block=`)

## Requirement

A link to a report can name one of its sections, `/reports/<id>?section=<section id>`, and the report opens there whatever its state: a draft opens its editor on that section (the redirect of the default page keeps the `section` parameter instead of dropping it), and a report that opens as a document shows that section in view. `/reports/<id>/document?section=<section id>` does the same directly. A section id the report does not have opens the report at its start, with no error. This is what "Open at this passage" lands on when a task's link names a section. A link to an analysis with `?block=` keeps working as it does today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a draft report, opening `/reports/<id>?section=<section id>` ends at `/reports/<id>/editor?section=<section id>` with that section the one being edited.
2. Given `/reports/<id>/document?section=<section id>`, the heading of that section is inside the visible part of the page.
3. Given a section id that does not exist, the report opens at its start and no error text shows.
4. Given a task whose reference links to `/reports/<id>?section=<section id>`, "Open at this passage" on the task lands on that section.
5. Opening `/reports/<id>` without the parameter behaves as before.

## Constraints

- Reuse the editor's existing `?section=`; add nothing to the service.
- No highlight of the exact words inside the section (pending row 241).
- Find every caller, consumer and test of what you touch (AGENTS.md rule 2) and list what you checked in the report.
- Tests only for what AGENTS.md rule 20 lists; a test that the change contradicts changes or goes in this ticket.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing how an analysis opens.
- A new route.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
