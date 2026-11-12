# Ticket 03 · The five task tools

Feature: `tasks-assistant` · Epic: `01-read-and-note` · Size: M · Depends on: `01-read-and-note/01-note-author-mark`, `01-read-and-note/02-assistant-origin`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 19)
- `.agents/skills/backend/SKILL.md` (MCP tools: one class per module, no logic in the tool)
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract")
- `services/mcp/README.md`; `services/mcp/Titration/*Tools.cs` (model: the Block or Library tools); `Titration/TitrationClient.cs`; `Titration.Mcp.Tests/TitrationToolTests.cs`, `ToolTests.cs`, `McpHost.cs`
- The generated client: `pnpm --filter @titration/titration build` then `pnpm --filter @titration/mcp build`; the generated type `Task` clashes with the project-wide alias `Task` for `System.Threading.Tasks.Task`, so qualify the generated one
- ADR `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`

## Requirement

`services/mcp` offers the task tools of the contract, each delegating to one operation of `services/titration` with no logic of its own: `titration_list_tasks(status?, q?)` and `titration_get_task(id)` read only; `titration_create_task(line, details?, dueOn?, reference?, conversation)` creates with origin `assistant` and that Conversation; `titration_update_task(id, line?, details?, dueOn?, reference?)` changes only the fields given and sends `via: assistant`; `titration_add_task_note(id, text)` sends `via: assistant`. Each description says in one sentence what the tool does in the product's words. No tool changes a task's status. A rejection of the service comes back as the tool's error with the service's reason. The README's tool list carries the five.

## Acceptance

1. The MCP server lists exactly five tools whose name contains `task`: `titration_list_tasks`, `titration_get_task`, `titration_create_task`, `titration_update_task`, `titration_add_task_note`; the first two are read only.
2. `GET /capabilities` of the assistant service lists the five.
3. The tool tests show: create sends origin `assistant` with the given Conversation; update keeps the fields not given; note and update send `via: assistant`.
4. No tool reaches the status operation.

## Constraints

- Names `titration_<action>` (ADR 0020).
- Logs carry the Organization, the person and the task id; never the line or the note text (rule 12).
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Which agent sees the tools and the instructions (ticket 04).
- A tool for status, delete or references search.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check` (when the workspace has it) and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
