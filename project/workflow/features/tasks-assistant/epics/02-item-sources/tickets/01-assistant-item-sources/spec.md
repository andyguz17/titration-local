# Ticket 01 · Sources that name things of the app

Feature: `tasks-assistant` · Epic: `02-item-sources` · Size: M · Depends on: `01-read-and-note/03-mcp-task-tools`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 19)
- `.agents/skills/backend/SKILL.md` (the NestJS rules)
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract"), decision 7
- `services/assistant/src/conversation/tool-source.ts`, `infrastructure/strands-event-mapper.ts`, `infrastructure/strands-assistant-harness.ts`, `delegate-tool.ts`, `send-turn/turn-runner.ts`, `send-turn/turn-recorder.ts`, `turn.ts`; `src/conversation/tools/README.md` (the `sources` return); `services/assistant/README.md` (the turn and event shapes)

## Requirement

A turn's sources can name things of the app: an `item` source is `{ kind, id, name, href }`, next to the existing run source, which does not change. A turn in which `titration_list_tasks` or `titration_get_task` answered ends with one item source per task those tools returned in that turn (`kind` `task`, `name` the line, `href` `/tasks?task=<id>`), in the order returned and without duplicates. They are stored with the turn and sent to the web like the run source. The mechanism is general: a later tool of another module adds its things the same way, with no change to the turn's shape. The README documents the shape.

## Acceptance

1. A turn answered from `titration_list_tasks` with two tasks stores and streams two item sources with `kind` `task`, the lines as names and `/tasks?task=<id>` as hrefs.
2. A task returned twice in the turn appears once.
3. A turn that used a run and no task tool has the same sources as before this ticket.
4. A reloaded Conversation answers the same sources.

## Constraints

- Existing consumers of sources keep working unchanged (find them all first, rule 2).
- No task line in logs (rule 12): ids only.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The web (ticket 02).
- Sources for created or changed tasks; a cap on how many sources a turn carries.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
