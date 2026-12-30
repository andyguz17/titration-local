# Ticket 02 · The decision record and the roadmap row

Feature: `assistant-study` · Epic: `01-design-and-decisions` · Size: S · Depends on: none

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 12, 19, 21)
- `docs/decisions/README.md` and `docs/decisions/0018-assistant-contract.md`, the amendment "Content-free traces and telemetry of a replayed session"
- `docs/decisions/0011-postgresql-for-service-persistence.md`, `docs/decisions/0041-assistant-model-providers.md`
- `ROADMAP.md`, "How this document is kept"
- `docs/modules/13-study/assistant-study/brief.md`

## Requirement

Write `docs/decisions/0052-a-record-with-content-to-study-the-assistant.md` and its row in the index. It decides: (1) the Study record holds content (what was sent to the model, thinking, answers, tool inputs and results); logs, traces and the telemetry file stay content-free exactly as ADR 0018 says, and nothing of the record reaches them; (2) it is off unless the installation turns it on, and is deleted after a period, 90 days by default; a Conversation the person deletes stays until then, marked; pictures are never kept; (3) it is built in the product, not with Langfuse, LangSmith or Phoenix, with the reasons, and its shape follows the OpenTelemetry GenAI conventions so it can be sent to one of them later; (4) insights come from fixed rules, never a model; (5) the page and the connector read every Organization of the installation and take no identity until identity exists, when they become Helios only; each row names its Organization; (6) the connector is a read-only Model Context Protocol endpoint of the Assistant service. Add a dated amendment line to ADR 0018 pointing at it. Add the feature to `ROADMAP.md`: a section "Study" with one row for `assistant-study`, its box in the map, and the counts of "Where we are"; the committer marks it shipped when the pull request is opened.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `docs/decisions/0052-a-record-with-content-to-study-the-assistant.md` exists with the six decisions and is listed in `docs/decisions/README.md`.
2. ADR 0018 has a dated line that names ADR 0052.
3. `ROADMAP.md` has a row for `assistant-study` that links the brief.

## Constraints

- An ADR states the decision, the alternatives and why; it does not describe code.
- First person is never used for the product owner in a document of the repository.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing AGENTS.md rule 12: the ADR explains that the record is not a log, a trace, an error message or a fixture.

## Definition of done

- The index and the record agree on number and title.
- Nothing committed; the report lists the files touched.
