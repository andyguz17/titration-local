# Ticket 02 · Read one Conversation and how its context grew

Feature: `assistant-study` · Epic: `03-reading-and-export` · Size: M · Depends on: `03-reading-and-export/01-read-period`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 19, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `services/assistant/README.md`
- `docs/design/modules/13-study/brief.md`, the screen of one Conversation

## Requirement

`GET /study/conversations/{id}` answers what the screen of one Conversation draws: its title, person, Organization and times; its figures (questions, context at the end and the share of the model's limit it fills, the share of input reused from the cache, tokens in and out); each time the Assistant stopped to think, in order, with its question, its input split into the five parts (instructions, tool definitions, questions and answers, tool results, documents) and how much was reused from the cache or paid in full; and its questions in order, each with its wait and how the wait was spent (thinking, deciding, using a tool, checking its page, a tool that failed, writing the answer) as lengths of time. An unknown id answers 404.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The five parts of every entry add up to its input tokens.
2. Reused plus paid equals the input tokens of every entry.
3. The spent times of a question add up to its wait.
4. An agent the Assistant handed work to is listed apart, with its own entries, and is not added to the Assistant's context.

## Constraints

- The limit of the model comes from the provider boundary of ADR 0041, never a number written here.
- The shapes are written in `services/assistant/README.md`, section "Study".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Insights of the Conversation (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests are deterministic and check structure, never wording the Assistant writes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Log lines keep ids, counts and sizes; nothing of the record reaches a log, a trace or an error message.
- `services/assistant/README.md` says what changed in its contract.
- Nothing committed; the report lists the files touched.
