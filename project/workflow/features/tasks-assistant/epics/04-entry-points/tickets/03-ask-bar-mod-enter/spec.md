# Ticket 03 · ⌘Enter on the Ask bar's task row

Feature: `tasks-assistant` · Epic: `04-entry-points` · Size: S · Depends on: `03-confirmation-card/02-generic-card`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract")
- `docs/design/mockups/tasks/Ask-Bar-Task.dc.html` (T8)
- `apps/web/src/pages/tasks/paletteSource.ts` (the disabled `task-assistant` row and its hint), `apps/web/src/shell/Palette.tsx` (key handling; `runTabRow` as the model), `shell/platform.ts` (`isModPressed`), `stores/assistant.ts` (`askHere`, `startAsking`); tests `apps/web/src/shell/Palette.tasks.test.tsx`
- `apps/web/src/stores/assistant.ts` (`connection`, `startAsking`), `apps/web/src/shell/AssistantNotConnected.tsx`, `apps/web/src/app.config.ts` (`assistantEnabled`): the same rule the head's Ask button follows

## Requirement

In the Ask bar, with a "task: …" line typed, the row "Do it with the assistant" is enabled and ⌘Enter (Ctrl+Enter outside macOS) runs it from any active row of the group; clicking the row does the same. It closes the Ask bar, opens the Assistant panel and sends a request for a task with that line, with the open page as context, so the Assistant answers with the confirmation of one task about that page. Enter (create) and Tab (open it in Tasks first) keep working as today. With an empty line after "task:" the row stays disabled. With the Assistant switched off or unavailable the row is disabled and ⌘Enter does nothing.

## Acceptance

1. On a page, ⌘K, "task: <line>", ⌘Enter: the Ask bar closes, the Assistant panel opens and a turn containing the line was sent.
2. The Assistant answers with a card whose button is "Accept 1 task"; after Accept the task exists with that line, origin `assistant` and a reference to the page.
3. Enter on the same line still creates the task directly; Tab still opens the form.
4. With the Assistant unavailable the row is disabled and ⌘Enter leaves the Ask bar open (web test).

## Constraints

- The shell owns the keys; no other Ask bar row changes its keys.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- ⌘Enter for rows of other groups.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
