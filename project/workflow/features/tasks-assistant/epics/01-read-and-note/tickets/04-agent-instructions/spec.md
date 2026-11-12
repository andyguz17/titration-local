# Ticket 04 · The agents know the task tools and their rules

Feature: `tasks-assistant` · Epic: `01-read-and-note` · Size: S · Depends on: `01-read-and-note/03-mcp-task-tools`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 19)
- `.agents/skills/backend/SKILL.md` (the NestJS rules)
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract"), decisions 1, 2, 5 and 6
- `services/assistant/README.md`; `services/assistant/.agent/agents/*.md` (the `tools` and `discover` lists and the instruction text); `src/conversation/infrastructure/system-prompt.ts`; `src/conversation/turn-context.request.ts`
- How the Analysis write tools are allowed to run with and without an approved Plan today: follow that mechanism, do not add a second one

## Requirement

From any page, the Assistant can use the five task tools (fixed or discoverable, the way the agent files already arrange tools). Its instructions say, in the product's words:

- It answers questions about tasks from the task tools, never from memory of the Conversation.
- A note is added directly and confirmed in one line.
- It never marks a task in progress, done or reopened: it says the person marks it themselves.
- Every task is for the person; asked to give one to someone else, it says assigning to others is not available yet.
- An explicit wording fix on one task is applied directly; a change of substance (a date, what the task is about, several tasks, anything it had to interpret) and every creation is confirmed first (the card is `03-confirmation-card/01`).
- When the thing a task is about has no tool it can see, it says so; it does not simulate the work.
- When a tool fails it says which tasks were done and which were not, with their lines.

The context the Assistant receives names the id of the Conversation (for `titration_create_task`) and the person's name.

## Acceptance

1. With two open tasks, one due tomorrow, "Which of my open tasks are due tomorrow?" is answered naming that task and not the other as due tomorrow.
2. "Add the note '…' to the task …" adds the note with `via` `assistant` and no confirmation card appears.
3. "Mark the task … as done" leaves the status open and the answer says the person marks it.
4. "Give the task … to Sofia" leaves the task for the person and the answer says assigning to others is not available yet.

## Constraints

- Instructions are text in the agent files; no rule per case in code.
- No health data or secrets in prompts or logs.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The confirmation card and creating tasks (`03-confirmation-card`).
- The task as turn context (`04-entry-points/02`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
