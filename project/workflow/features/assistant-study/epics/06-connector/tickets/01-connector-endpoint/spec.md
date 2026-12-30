# Ticket 01 · The read-only connector

Feature: `assistant-study` · Epic: `06-connector` · Size: M · Depends on: `04-insights/02-insights-in-reads`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 19, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `services/assistant/README.md`
- `docs/decisions/0052-a-record-with-content-to-study-the-assistant.md`, decision 6
- `apps/web/Caddyfile:56-62` and `apps/web/vite.config.ts:107-110` (the Assistant's routes are already forwarded under `/api/assistant/`)
- `services/mcp/README.md` (the tool service of the Assistant: a different server, not touched)

## Requirement

Serve a Model Context Protocol endpoint at `/study/mcp` of the Assistant service, over streamable HTTP, stateless, with four tools that answer what the reads answer: `study_list_insights` (a period), `study_list_conversations` (a period, optionally one insight), `study_get_conversation` (an id) and `study_get_question` (a Conversation and a question, with every step and its content). Each tool is marked read-only and has a description an agent can choose from. With the record off the tools answer an error that says so. It uses the official TypeScript SDK of the protocol, added as a dependency of the service.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A client that connects to http://localhost:3300/study/mcp and lists tools gets exactly the four.
2. `study_list_conversations` answers the Conversations the period read answers.
3. `study_get_question` answers the steps with what was sent and what came back.
4. The same calls work through the web at `/api/assistant/study/mcp`.

## Constraints

- No tool changes anything.
- The connector takes no identity until identity exists (ADR 0052); it reads every Organization of the installation.
- The descriptions say what a tool returns, in plain words; they never tell an agent how to behave.
- The new dependency is named in the report with its licence.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Assistant using this connector: it is for agents outside the product.
- Authentication.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests are deterministic and check structure, never wording the Assistant writes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Log lines keep ids, counts and sizes; nothing of the record reaches a log, a trace or an error message.
- `services/assistant/README.md` says what changed in its contract.
- Nothing committed; the report lists the files touched.
