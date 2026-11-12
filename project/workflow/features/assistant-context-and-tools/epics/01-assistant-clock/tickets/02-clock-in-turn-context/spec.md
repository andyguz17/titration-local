# Ticket 02 · Clock in the turn context

Feature: `assistant-context-and-tools` · Epic: `01-assistant-clock` · Size: M · Depends on: `01-assistant-clock/01-organization-clock-read`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-context-and-tools/brief.md` (decisions 1 and 2, givens)
- `docs/decisions/0018-assistant-contract.md` (turn context and the "Selection as context" amendment)
- `services/assistant/src/conversation/infrastructure/system-prompt.ts` (`contextBlock`, `systemPromptOf`) and `system-prompt.spec.ts`
- `services/assistant/src/conversation/infrastructure/harness-agent-factory.ts` (`instructionsOf`, `PROMPT_CACHE`)
- `services/assistant/src/conversation/infrastructure/titration-document-library.ts` (the existing direct HTTP call to Titration: URL from `config.titrationUrl`, identity and correlation headers)
- `services/assistant/src/conversation/turn.ts` (`TurnContext`), `send-turn/send-turn.request.ts`
- `services/assistant/README.md`, sections "Send a turn" and logging

## Requirement

At the start of every turn the Assistant service reads the Organization clock from Titration (`GET /organization/clock`, with the turn's Organization, user, role and correlation headers) and writes it into the context block of the system prompt, for the orchestrator and for every subagent of that turn. The value is read once per turn and stays the same for every model call of the turn, a resumed turn included.

The line, in the Organization's zone, with the time to the minute and the weekday:

```
The current date and time is 2026-11-09 14:32 (Monday) in the Organization's time zone, America/Chicago.
```

When the read fails for any reason (no answer within a short named timeout, a non-200 status, a body without the fields) the turn goes on and the line is, from the service's own clock:

```
The current date and time is 2026-11-09 20:32 (Monday) UTC. The Organization's time zone is not known for this turn.
```

and the service logs one warning `assistant.clock` with the Organization, Conversation, turn and correlation ids and the cause.

## Acceptance

1. Given the stack is up, when a person asks the Assistant "What is today's date, what time is it and which time zone are you using?", then the answer gives the current date and time of America/Chicago and names that zone, with no question back.
2. The context block of a turn contains exactly one clock line, in the first format when Titration answered and in the second when it did not; unit tests cover both and the format (date, 24-hour time to the minute, weekday in English, zone id).
3. A failed clock read never fails or delays the turn beyond the timeout, and logs exactly one `assistant.clock` warning with the ids named above and no body content.
4. Two model calls of the same turn carry the same clock line (unit test); the page's `context` sent by the web is unchanged and still validated as before.

## Constraints

- The clock is server-side: the web sends nothing new and `CONTEXT_SHAPE` does not change.
- The date and time come from Titration's `observedAt` converted to `timeZone`; the service's own clock is used only in the fallback.
- No prompt text in TypeScript beyond the context block's own lines, as the existing lines are (README, "Agents").
- Time to the minute, never seconds: the prompt cache breakpoint sits after the context block.
- No protected health information or secrets in the log line (rule 12).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Agent instructions and skills (ticket 03).
- Reporting Titration in the Assistant's `/health`.
- A tool that returns the date.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- `services/assistant/README.md` documents the clock line, the fallback and the `assistant.clock` log line where it documents the context block and the logs.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
