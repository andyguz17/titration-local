# Ticket 02 · Insights in the three reads

Feature: `assistant-study` · Epic: `04-insights` · Size: M · Depends on: `04-insights/01-rules`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 19, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `services/assistant/README.md`
- `docs/design/modules/13-study/brief.md`, "Needs attention" on each screen

## Requirement

The three reads carry the insights. The period gains `insights`: the six, in the order Urgent, Watch, Note, each with its name, its short name, its urgency, what it found in a sentence, its rule in words, its cost, the number of Conversations it touches and of questions it flags, and its count per day; each question and each Conversation of the period gains the insights that flag it; `conversations` come ordered by the most urgent flag, then by the number of flags, then newest first; `?insight=<name>` keeps only what that insight flags. One Conversation gains its findings, the most urgent first, each with the request where it happened. One question gains its findings, each with the steps involved and a sentence.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The period answers six insights even when none flags anything, with zeros.
2. A Conversation flagged by an Urgent insight comes before one flagged only by Watch or Note.
3. `?insight=slow` answers only the questions and Conversations it flags; an unknown name answers 400 `invalid_insight`.
4. The sentence of a finding states numbers from the record, for example the seconds lost.

## Constraints

- The shapes are written in `services/assistant/README.md`, section "Study".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any screen.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests are deterministic and check structure, never wording the Assistant writes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Log lines keep ids, counts and sizes; nothing of the record reaches a log, a trace or an error message.
- `services/assistant/README.md` says what changed in its contract.
- Nothing committed; the report lists the files touched.
