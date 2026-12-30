# Ticket 02 · The steps of a question say what they touched

Feature: `study-resources` · Epic: `06-screens` · Size: S · Depends on: `03-reads/02-question-steps-touch`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/13-study/brief.md`
- `apps/web/README.md`, section "Study page"
- `apps/web/src/pages/study/` (every file) and `apps/web/src/services/assistant/assistant.contract.ts` (the Study types)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/proposal/project/Study-Question.dc.html`
- `apps/web/src/pages/study/StudyQuestionSteps.tsx`, `studyQuestionView.ts` (`namedSteps`)

## Requirement

A step that touched a view, a calculation, a SQL query or a SQL view is named in words with the name in code type: "Made the view <name>", "Read the view <name>", "Queried the view <name>", "Made the calculation <name>", "Changed the calculation <name>", "Ran the calculation <name>", "Deleted the calculation <name>", "Looked at what there was to use"; a step that touched several names the first and says "and N more". The name of the tool moves to the small line under the title of the picked step. The picked step shows a line with what it touched (kind, name, "Made here" or "Already there", "moment N of M") that leads to the page of the Conversation with that thing picked. Steps that touched nothing read as today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A step in which a view was made reads "Made the view <name>" in the list and in the lanes' labels.
2. The picked step shows the tool's name in its small line and the line of what it touched; clicking it opens the Conversation with `thing=` in the address.

## Constraints

- Words on screen and in files: Study, Conversation, question, step, view, calculation, SQL query, SQL view, flag. Never "turn", "cycle", "trace", "request", "chat", "resource" as a label on screen (the boards say "What it made and used").
- No test of looks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Flags on this page: ticket `05-flags-on-screen`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/web test`). No test asserts colours, borders, classes or copy.
- `pnpm --filter @titration/web check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
