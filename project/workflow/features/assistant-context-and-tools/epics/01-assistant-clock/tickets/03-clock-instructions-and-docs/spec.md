# Ticket 03 · Clock instructions and docs

Feature: `assistant-context-and-tools` · Epic: `01-assistant-clock` · Size: S · Depends on: `01-assistant-clock/02-clock-in-turn-context`

## Read first

- `AGENTS.md` (rules 1, 3, 8, 9, 13)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-context-and-tools/brief.md` (decisions 1 and 2)
- `services/assistant/.agent/README.md` (knowledge file rules: vocabulary, generic orchestrator, skills under 150 lines, guarded index)
- `services/assistant/.agent/agents/assistant.md` (line "the last twelve months ending today" and the New analysis guidance around it)
- `services/assistant/.agent/skills/pages/page-home/SKILL.md` (mentions today's date on Home)
- `docs/decisions/0018-assistant-contract.md` (how amendments are written, the latest at the end)
- `services/assistant/README.md`, section "Send a turn"

## Requirement

The Assistant's instructions tell it where "today" comes from and what to do with it: the context block states the current date, time and the Organization's time zone; relative periods ("the last twelve months", "this week", "ending today") are computed from that date; it never asks the person for today's date or for a yyyy-MM-dd value it can compute. When the context says the zone is not known (the UTC fallback) it uses the UTC date and, if the day matters to the answer, says the date is in UTC.

ADR 0018 gains a dated amendment (2026-11-09, "Clock in the context block") recording: the server reads the Organization clock from Titration once per turn, the two line formats, minute precision and why, and the UTC fallback.

## Acceptance

1. Given the stack is up and the person is on New analysis, when they send "Create an analysis called Weekly pending rate in Discharge from the TPAD template and open it" and accept the Plan, then the analysis is created and opened without the Assistant asking for a date.
2. `services/assistant/.agent/agents/assistant.md` states the rule above in the Assistant's own instruction style; no knowledge file tells the Assistant to ask the person for the date.
3. `docs/decisions/0018-assistant-contract.md` ends with the amendment described above.
4. The knowledge file guards (`agent-knowledge-files.spec.ts`, `knowledge-index.spec.ts`) pass.

## Constraints

- Prompt text lives in the `.agent` files, never in TypeScript.
- The orchestrator stays generic: the rule is about dates, not about one template.
- Vocabulary: Assistant, Conversation, Plan, Organization (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any code change in `src/`.
- Rewording skills beyond the sentences that concern the date.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
