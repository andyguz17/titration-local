# Ticket 01 · A confirmation that carries its presentation

Feature: `tasks-assistant` · Epic: `03-confirmation-card` · Size: L · Depends on: `01-read-and-note/04-agent-instructions`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 19)
- `.agents/skills/backend/SKILL.md` (the NestJS rules)
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract"), decisions 3 and 6, "Contract" and the card copy
- `services/assistant/src/conversation/tools/confirm-plan.ts`, `plan-step.ts`, `tools/README.md`, `confirmation.ts`, `turn.ts`, `assistant-event.ts`, `send-turn/`, `resume-turn/`, `waiting-turn-closer.ts`, `infrastructure/postgres-conversation-store.ts` and its migrations; `services/assistant/.agent/agents/*.md`; `services/assistant/README.md`
- ADR `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (one Plan, one confirmation)
- The unused placeholder `TurnProposal` / the `proposal` event: find every consumer (rule 2) and remove it if nothing emits it, or leave it untouched; say which in the report

## Requirement

The confirmation of a Plan can carry how it is shown. `confirm_plan` accepts an optional `presentation` (`kind`, a free word such as `tasks`; `acceptLabel`) and an optional `detail` per step; the Plan's name is the card's title. They are stored with the waiting turn, sent to the web with the confirmation and answered again when the Conversation is reloaded. Without a presentation the confirmation is a Plan exactly as today, including its limit of steps; with one, the limit does not apply. Accept, Reject, asking for changes and the progress of each step work as for any Plan.

The agents' instructions use it for tasks:

- Asked for tasks (from notes, a request, the open page), the Assistant works out the tasks itself and confirms once with kind `tasks`, title "N tasks from <where>", one step per task (text the line; detail "for <person> · by <weekday or date>", or "for <person>" without a date) and Accept label "Accept N tasks" ("Accept 1 task"). After Accept it creates each task with `titration_create_task`, marking each step as it goes, and says what was created. Nothing is created before Accept or after Reject. With nothing to make a task of, it says so in words and shows no card.
- A change of substance to existing tasks is confirmed the same way: one step per task that changes, text the task's line, detail the change ("by Friday, was Wednesday"; "line was: <old line>"), Accept label "Accept change" / "Accept N changes"; after Accept it applies each with `titration_update_task`.
- When a create or update fails, the answer says which tasks were done and which were not, with their lines.

## Acceptance

1. A `confirm_plan` with a presentation and step details pauses the turn; the waiting turn answers the presentation and the details through the Conversation's read and its stream.
2. A `confirm_plan` without a presentation behaves and answers exactly as before (the existing tests pass unchanged).
3. With a presentation, more steps than the Plan limit are accepted.
4. After Accept the turn resumes and the steps can be marked one by one; after Reject the turn ends and no task tool ran.
5. Asked for tasks from four lines of notes, the Assistant confirms once with kind `tasks`, four steps and "Accept 4 tasks"; no task exists until Accept; after Accept four tasks exist with origin `assistant` and the Conversation's id.

## Constraints

- One confirmation mechanism: extend `confirm_plan`, do not add a second pause or a proposal store.
- The presentation is data from the Assistant; the service does not know what a task is.
- Logs carry the Organization, the person, the Conversation id and the task ids; never lines or notes (rule 12).
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The card in the web and `@helios/ui` (ticket 02).
- A sentence on the Tasks page; any notice outside the Conversation.
- A status tool.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
