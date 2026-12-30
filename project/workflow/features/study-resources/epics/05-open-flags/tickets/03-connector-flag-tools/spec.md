# Ticket 03 · The connector lets an agent flag, remove a flag and mark reviewed

Feature: `study-resources` · Epic: `05-open-flags` · Size: M · Depends on: `05-open-flags/02-reads-carry-flags`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md`, sections "Study record" and "Study"
- `docs/decisions/0052-*.md`
- `services/assistant/src/conversation/study-connector/study-connector.ts` and `study-connector-reader.ts`
- `docs/external-agents/` if present on the branch (how the connector teaches an agent)

## Requirement

The Study connector gains three tools that call the actions of ticket 01: `study_add_flag`, `study_remove_flag` and `study_mark_reviewed`. Their descriptions teach an agent how to review: read the Conversation and its questions, look at the flags already there, leave a flag only for what has none, use the words of a kind that exists when it fits and new words when it does not, say why in one or two sentences, and finish with `study_mark_reviewed`. A flag left through the connector has `by.type` `agent`; the tool takes the agent's name as an argument. The description of `study_get_conversation` no longer ends in "x". The web's "Connect an agent" panel text and `services/assistant/README.md` say the connector also writes flags.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `tools/list` names the four read tools, `study_get_resource` and the three new ones.
2. `study_add_flag` through the connector leaves a flag that the Conversation read lists with `foundBy` `agent`.
3. `study_remove_flag` removes it.
4. The same works through the web's address `/api/assistant/study/mcp`.

## Constraints

- The connector writes flags and reviews and nothing else.
- Tool descriptions say what the tools do; they never tell the agent what it cannot do or what used to exist.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A model on the server.
- The web screens.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/assistant test`; database specs with `ASSISTANT_TEST_DATABASE_URL`).
- `pnpm --filter @titration/assistant check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
