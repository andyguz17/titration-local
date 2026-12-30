# Ticket 01 · The six rules

Feature: `assistant-study` · Epic: `04-insights` · Size: M · Depends on: `03-reading-and-export/03-read-question`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 19, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `services/assistant/README.md`
- `docs/modules/13-study/assistant-study/brief.md`, "The six rules"
- `docs/decisions/0052-a-record-with-content-to-study-the-assistant.md`, decision 4

## Requirement

Six rules, each a function of the record and nothing else, each with a fixed urgency. Urgent: **Guessed a column** (a call of `hfs_run_sql` fails with an error that names a missing column and the next call of it to the same view goes through; it costs the failed call plus the time until that next call starts) and **No answer** (a question ends and no text was sent to the person). Watch: **Slow** (a question takes more than 3 times the median wait of the period, when the period has 10 questions or more) and **Asked again** (a question whose words, lower-cased and without punctuation, share 80% or more with the question before it in the same Conversation). Note: **Context wasted** (one tool result is more than a third of the context at the end of the Conversation and no later request of it refers to a value from it) and **Cache lost** (between two requests of the same agent in a Conversation the tokens reused from the cache drop to no more than the instructions; it costs the tokens paid in full on that request). Each finding names the question, the step or the request where it happened and its cost in seconds or tokens.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Each rule has tests with a record that must be flagged and one that must not.
2. The same record gives the same findings every time.
3. The thresholds (3 times, 10 questions, 80%, a third) are named constants, each used in one place and said in the rule's words.

## Constraints

- No model is called and no setting changes a rule.
- A rule reads the record only through the store; it never reads the Conversation's own tables.
- The words of a rule shown to a person come from one place, used by the reads and by the connector.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rules about whether an answer was right.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests are deterministic and check structure, never wording the Assistant writes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Log lines keep ids, counts and sizes; nothing of the record reaches a log, a trace or an error message.
- `services/assistant/README.md` says what changed in its contract.
- Nothing committed; the report lists the files touched.
