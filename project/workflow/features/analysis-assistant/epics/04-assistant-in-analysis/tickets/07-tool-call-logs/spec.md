# Ticket 07 · Tool-call logs

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Size: S · Depends on: `02-mcp-tools/05-assistant-mcp-per-turn-and-apphost`, `03-client-tools-and-confirmations/03-web-client-tool-registry-and-action-lines`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` ("Given, not asked": every tool call logged with Organization, user, conversation, turn and tool, no PHI)
- `docs/modules/02-analysis/analysis-assistant/brief.md` ("Contracts and data": every tool call is logged with Organization, user, analysis and conversation ids; no PHI)
- `AGENTS.md` (rules 11, 12, 13)
- `.agents/skills/backend/SKILL.md` (structured logs, what never goes in them)
- `services/assistant/src/conversation/infrastructure/logger-assistant-telemetry.ts`, `turn-observer.ts`, `strands-event-mapper.ts` (where tool events pass), `src/correlation/`
- `services/mcp` logging of epic 02 ticket 01
- `docs/design/05-pending.md` row 112 (AI consumption page later; nothing aggregates yet)

## Requirement

One structured log line per tool call in the Assistant, whatever the source, and the MCP's line correlated to it.

- Assistant: `assistant.tool` with `organization`, `user`, `conversation`, `turn`, `callId`, `tool`, `source` (local, mcp, client), `agent`, `analysis` (the `context.item.id` when the item is an analysis), `durationMs`, `ok`, and `error` (the sentence) when not ok. For client tools the duration is the wait between `paused` and `resume`. Never the input, the result, SQL text, code or answer text.
- MCP: its tool line (ticket 01 of epic 02) carries the `X-Correlation-Id` as `correlation`, equal to the turn's correlation id the Assistant logs, so the two lines join.
- `confirm_plan` logs `decision` and the wait in `durationMs`; the plan text is not logged.
- A unit test feeds a tool result containing a marker string and asserts no log line contains it.

## Acceptance

1. Given a turn that called `titration_get_view_sample_rows` and `read_analysis`, when the assistant log is read, then there is one `assistant.tool` line per call with the fields above, `source` `mcp` and `client` respectively, and `analysis` set to the analysis id.
2. Given that turn, when the MCP log is read, then the `titration_get_view_sample_rows` line has `correlation` equal to the `assistant.tool` line's turn correlation.
3. Given a `confirm_plan` accepted after 10 s, when the log is read, then its line has `decision` `accept` and `durationMs` of at least 10000, and no line contains the plan sentence.
4. Given a tool result containing the string `MARKER-PHI-123` in a unit test, when the turn is logged, then no line contains it.

## Constraints

- JSON lines through the existing logger; no new logging library.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Aggregation or an Admin page (pending row 112).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green (and the MCP's if touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
