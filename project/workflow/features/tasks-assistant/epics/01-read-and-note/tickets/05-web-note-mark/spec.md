# Ticket 05 · The Assistant's mark in Activity

Feature: `tasks-assistant` · Epic: `01-read-and-note` · Size: S · Depends on: `01-read-and-note/01-note-author-mark`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract")
- `apps/web/src/pages/tasks/TaskDetail.tsx` and its Activity; `apps/web/src/services/tasks/`, `stores/tasks.ts`, `stores/tasks.fixture.ts`; tests `apps/web/src/shell/TaskStatusNotes.test.tsx`, `TaskDetail.test.tsx`
- The mark the Conversation uses for the Assistant in `@helios/ui`; `pnpm --filter @titration/web generate` refreshes the types from the OpenAPI document

## Requirement

In a task's Activity, a line written through the Assistant (`via` `assistant`: a note or an edit) shows the Assistant's mark from `@helios/ui` next to the person's name, with the accessible text "through the Assistant". Lines without it look as today.

## Acceptance

1. A note added with `via: assistant` shows its text, the person's name and the text "through the Assistant" (visible or as the mark's accessible name).
2. A note added by hand shows no such text.
3. An `edited` line written through the Assistant shows it too.

## Constraints

- Library parts only; no restyling in the app, no hex colours.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- "From the Assistant" (`03-confirmation-card/03`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
