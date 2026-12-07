# Ticket 02 · The Assistant's task tools accept a quote and a section

Feature: `tasks-page` · Epic: `01-task-passage` · Size: S · Depends on: `01-task-passage/01-reference-passage`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-page` (branch `feat/tasks-page`). Paths below are relative to it.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/07-tasks/tasks-page/brief.md`
- `docs/design/modules/07-tasks/brief.md` ("Agent interactions")
- `services/mcp/README.md`
- `services/mcp/Titration/TaskTools.cs`
- `services/mcp/Titration.Mcp.Tests/TaskToolTests.cs`
- `services/assistant/.agent/agents/assistant.md`, `services/assistant/.agent/skills/product/tool-choice/SKILL.md` ("### Tasks")

## Requirement

`titration_create_task` and `titration_update_task` accept an optional `quote` and `section` with the reference and pass them to the service; `titration_get_task` and `titration_list_tasks` return them when the task has them. The tool descriptions say in plain words what the two are (the words the task points at; the part of the report or analysis they are in).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given `titration_create_task` called with a reference that has a quote and a section, the request sent to the service carries both, and the tool's answer shows them.
2. Given a call without them, the request is the one sent today.
3. `titration_get_task` on a task that has them returns both.
4. The MCP test suite is green and has at least one test whose name contains `Quote` covering statements 1 and 3.

## Constraints

- Tools stay thin adapters over the service (ADR 0014 point 8); no validation duplicated in the tool.
- Do not script how the Assistant behaves: no new instruction in the agent's skills about when to quote. Only the tool descriptions change.
- Update `services/mcp/README.md` where it lists the task tools' inputs.
- English in every file; vocabulary of AGENTS.md rule 9 (the Assistant, a Conversation; never "chat").
- Find every caller, consumer and test of what you touch (AGENTS.md rule 2) and list what you checked in the report.
- Tests only for what AGENTS.md rule 20 lists; a test that the change contradicts changes or goes in this ticket.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Never start, stop or kill a stack; never commit the port shift. Ports of this feature: web 5374, titration 5362, catalog 6206.

## Out of scope

- A tool that changes a status.
- Any change in `services/assistant` beyond what a renamed input forces.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
