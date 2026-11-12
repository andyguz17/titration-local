# Ticket 02 · Do it with the assistant

Feature: `tasks-assistant` · Epic: `04-entry-points` · Size: M · Depends on: `01-read-and-note/04-agent-instructions`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 19)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract"), decision 2 and "Contract" (turn context)
- `docs/design/mockups/tasks/Main.dc.html` (T1, the task head)
- `apps/web/src/pages/tasks/TaskDetail.tsx` (the disabled action, about line 116); `apps/web/src/shell/currentPage.ts` (`useCurrentPage`, today an item only for an analysis), `stores/assistant.ts` (`contextOf`, `startAsking`); `ContextChip` in `@helios/ui`
- `services/assistant/src/conversation/turn-context.request.ts`, `conversation-request.ts`, `infrastructure/system-prompt.ts`; `services/assistant/README.md` (the turn's `context`)
- `apps/web/src/stores/assistant.ts` (`connection`, `startAsking`), `apps/web/src/shell/AssistantNotConnected.tsx`, `apps/web/src/app.config.ts` (`assistantEnabled`): the same rule the head's Ask button follows

## Requirement

"Do it with the assistant" in the task head is enabled: it opens the Assistant panel on a new Conversation whose context is that task. The context chip shows the task's line. The turn context carries the task as the item (`id`, kind `task`, the line as label) with its details, its status and its reference (kind, label, address) when it has them; the assistant service accepts them and gives them to the Assistant, so "this task" needs no explanation. Nothing is sent automatically. Whenever a task is open on the Tasks page, a Conversation started there carries the same context.

What the Assistant does next follows its instructions: it works on the thing the task is about with the tools it has; without a tool for that thing it says so; it never changes the task's status. The action follows the rule of the head's Ask button when the Assistant is switched off or unavailable.

## Acceptance

1. Choosing the action on a task opens the Assistant panel with a context chip showing the task's line.
2. "What is this task about?" is answered with the task's line and the name of its reference, with no id typed by the person.
3. On a task about a page with no Assistant tools, "Do it" yields an answer saying it has no tool for that yet; no confirmation card appears and nothing changes.
4. "Mark it done" leaves the task Open.
5. A turn context with an unknown item kind or without the new fields is accepted as before (existing tests pass).
6. With the Assistant unavailable the action is disabled with the existing notice (web test).

## Constraints

- The context is validated at the edge of the assistant service; details are free text and never logged (rule 12).
- No tool of Report, CDS Hooks or another module is added here.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Marking the task done when the work ends.
- A different chip design: the library's `ContextChip` as is.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
