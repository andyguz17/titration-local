# Ticket 05 · Decision record: Strands harness

Feature: `assistant-strands-harness` · Epic: `01-assistant-answers` · Size: S · Depends on: `01-assistant-answers/02-send-message-stream`

## Read first

- `AGENTS.md` (rules 3, 4, 8, 13, 16)
- `docs/decisions/README.md` (format, numbering, index table, Status rules), `docs/decisions/0000-template.md`
- `docs/decisions/0004-services-one-folder-each.md`, `docs/decisions/0005-cqrs-and-clean-boundaries.md`
- `.claude/workflow/features/assistant-strands-harness/brief.md`, section "Decisions from the briefing" (rows 1, 1b, 2, 5, 6, 8)
- `services/assistant/README.md` (as changed by tickets 01 and 02)

## Requirement

`docs/decisions/0010-strands-harness-for-the-assistant.md` exists, under one screen, in the repository's ADR format: heading `# 0010 · <title>`, `**Status:** Proposed`, `**Date:** 2026-10-19`, sections `## Context`, `## Decision`, `## Alternatives considered`, `## Consequences`. It records: the Assistant service runs the Strands harness (`@strands-agents/harness`, TypeScript) inside `services/assistant`, consistent with ADR 0004; the model provider is the Anthropic API with the model id as configuration; the harness's built-in tools and long-term memory are off; tools come from MCP servers and from the service's own registry, mapping one to one onto the action catalog (ADR 0005); when a harness default does not fit, that piece is replaced with the Strands SDK component, never by forking the harness. Alternatives: the bare Strands SDK, a Python Strands service, hand-written agent loop over the Anthropic SDK. Consequences: dependency on Strands release cadence, sessions and tools are configuration, Node 22+.

`docs/decisions/README.md` gains the index row `| [0010](0010-strands-harness-for-the-assistant.md) | ... | Proposed | 2026-10-19 |` in the table's format. `services/assistant/README.md` links the record in one line.

## Acceptance

1. Given the repository, when the file is opened, then it has the exact heading, Status, Date and the four sections, and fits in about 60 lines.
2. Given `docs/decisions/README.md`, when the index table is read, then a row for 0010 exists with the same title as the record and Status Proposed.
3. Given `services/assistant/README.md`, when read, then one line points to ADR 0010.
4. Given the record text, when searched, then it contains no "chat", "tenant" or "agent-harness" as a name (ADR 0004 rejected that name).

## Constraints

- English; one line per fact; link to the brief sections and the Strands documentation rather than copying them.
- Do not change other records except nothing; ADR 0004 stays as it is (the runtime is unchanged).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- ADR 0011 about PostgreSQL (epic 03).
- Any code change.

## Definition of done

- The record and the index row exist and read correctly; `pnpm check` at the root still passes (docs are not checked, but nothing else may break).
- No dead text, no placeholder left from the template.
- Nothing committed; the report lists the files touched.
