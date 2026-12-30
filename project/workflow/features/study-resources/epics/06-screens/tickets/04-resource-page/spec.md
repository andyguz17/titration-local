# Ticket 04 · The page of one view or calculation across Conversations

Feature: `study-resources` · Epic: `06-screens` · Size: M · Depends on: `03-reads/04-one-resource`, `06-screens/03-week-lists`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/13-study/brief.md`
- `apps/web/README.md`, section "Study page"
- `apps/web/src/pages/study/` (every file) and `apps/web/src/services/assistant/assistant.contract.ts` (the Study types)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/proposal/project/Study-Resource.dc.html`
- `apps/web/src/pages/study/routes.tsx`, `StudyConversationPage.tsx` (a Study page with its store and states)
- `packages/ui` charts used by the Study pages

## Requirement

A new page of Study at `/study/things/:kind/:name`, as the board `Study-Resource`: the breadcrumb, the kind, the name and "Already there" or "Made by the Assistant" with where it came from; the figures; "How it was used" (the three ways with their counts); "Made again" (views that repeat it, left out when none); "Its uses, day by day" (a bar per day of the period, failed in the failure colour); "Where it is referenced" (left out when nothing reads it); and "Conversations that used it", each row opening that Conversation with this thing picked. The period comes from the first page (in the address). It is reached from the rows of "What it made and used" on the first page and from "Across all Conversations" on the page of a Conversation (this ticket adds that link). Loading, off, empty and error follow the other Study pages; an unknown thing says "Study has no record of this in the period."

## Acceptance

Observable statements; the validator checks them from the outside.

1. From the first page, a row of "What it made and used" opens the page with the name as title.
2. "Conversations that used it" lists the Conversation of the precondition and its row opens it with `thing=` in the address.
3. An address with an unknown name shows "Study has no record of this in the period."

## Constraints

- The chart follows the charts of the product (`packages/ui`), at the page's scale.
- No cards, no modals.
- Words on screen and in files: Study, Conversation, question, step, view, calculation, SQL query, SQL view, flag. Never "turn", "cycle", "trace", "request", "chat", "resource" as a label on screen (the boards say "What it made and used").
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Editing or deleting a view from Study.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/web test`). No test asserts colours, borders, classes or copy.
- `pnpm --filter @titration/web check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
