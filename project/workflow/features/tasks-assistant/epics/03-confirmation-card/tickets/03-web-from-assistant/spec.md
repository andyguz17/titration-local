# Ticket 03 · From the Assistant

Feature: `tasks-assistant` · Epic: `03-confirmation-card` · Size: S · Depends on: `01-read-and-note/02-assistant-origin`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract"), decision 8
- `apps/web/src/pages/tasks/TaskDetail.tsx` (From), `rows.ts` (the row's origin text), `TasksLanding.tsx`; `apps/web/src/stores/assistant.ts` and `shell/AllConversations.tsx` (how a Conversation is opened by id); tests in `apps/web/src/shell/TaskDetail.test.tsx`, `TasksNavigation.test.tsx`
- `pnpm --filter @titration/web generate` refreshes the types

## Requirement

A task whose origin is `assistant` says so: the row reads "From the Assistant · <age>" where the others read "Created by hand" or "From the Ask bar", and the task's From reads "From the Assistant" with the link "Open the Conversation", which opens the Assistant panel on that Conversation. When that Conversation does not exist any more (or the Assistant is unavailable) the text shows without the link.

## Acceptance

1. A task created with origin `assistant` shows "From the Assistant" in its row and in From.
2. With an existing Conversation, "Open the Conversation" opens the Assistant panel showing that Conversation's turns.
3. With a Conversation id that does not exist, From shows "From the Assistant" and no link.

## Constraints

- Library parts only.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Listing the Conversations of a task; a link back from the Conversation to the task beyond the sources.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
