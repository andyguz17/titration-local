# Ticket 02 · The sources line opens the thing

Feature: `tasks-assistant` · Epic: `02-item-sources` · Size: S · Depends on: `02-item-sources/01-assistant-item-sources`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract"), decision 7
- `apps/web/src/shell/AssistantAnswerView.tsx` (`SourcesLine`), `apps/web/src/stores/assistant.turns.ts`, `apps/web/src/services/assistant/assistant.contract.ts`; the sources parts of `@helios/ui`; `apps/web/src/shell/href.ts`

## Requirement

Under an answer, the sources line shows item sources as links with the thing's name; choosing one goes to its address in the app (a task: the Tasks page with that task open) and the Conversation stays open. Run sources show as today; an answer with both shows both. Every item source is shown; the line wraps.

## Acceptance

1. After "List my open tasks" with two open tasks, the sources line under the answer holds two links named after the two lines.
2. Choosing one shows `/tasks` with `task=<id>` in the address and that task open; the Assistant panel is still open.
3. After a reload of the page the same links show under that answer.

## Constraints

- Library parts only; the shell owns navigation.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Icons per kind beyond what the library's source part already draws.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
