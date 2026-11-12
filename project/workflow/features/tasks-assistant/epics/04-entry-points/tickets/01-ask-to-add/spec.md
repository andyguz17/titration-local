# Ticket 01 · Ask to add

Feature: `tasks-assistant` · Epic: `04-entry-points` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract")
- `docs/design/mockups/tasks/Main.dc.html` (T1)
- `apps/web/src/pages/tasks/TasksLanding.tsx` (the disabled Ask to add, about line 114) and `TasksStates.tsx`; tests `apps/web/src/shell/TasksStates.test.tsx`, `TasksNavigation.test.tsx`
- `apps/web/src/stores/assistant.ts` (`connection`, `startAsking`), `apps/web/src/shell/AssistantNotConnected.tsx`, `apps/web/src/app.config.ts` (`assistantEnabled`): the same rule the head's Ask button follows

## Requirement

Ask to add under the task list (and in the empty state) is enabled: it opens the Assistant panel on a Conversation whose context is the Tasks page, with the composer empty and focused. It follows the rule of the head's Ask button for an Assistant that is switched off or unavailable: disabled, with the existing notice.

## Acceptance

1. Choosing Ask to add opens the Assistant panel and the focus is in its composer.
2. A request sent from there carries the Tasks page as its context (the context chip shows Tasks).
3. With the Assistant unavailable, Ask to add is disabled and the existing notice is reachable from it (web test).

## Constraints

- No new component; the note under the list stays.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A prefilled prompt.
- "N tasks waiting in the conversation": removed by decision 4; do not add it.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
