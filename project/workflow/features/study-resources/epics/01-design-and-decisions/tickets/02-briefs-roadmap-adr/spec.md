# Ticket 02 · The feature brief, its roadmap row and the amended decision

Feature: `study-resources` · Epic: `01-design-and-decisions` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 3, 4, 8, 13, 19, 21)
- `ROADMAP.md`, sections "How this document is kept" and "Study"
- `docs/modules/13-study/README.md` and `docs/modules/13-study/assistant-study/brief.md` (the shape to follow)
- `/home/andres/Helios/titration/.claude/workflow/templates/feature-brief.md`
- `docs/decisions/0052-*.md`
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md` (everything: it is the source of the feature brief)

## Requirement

Write `docs/modules/13-study/study-resources/brief.md` from the workflow brief: scope, behaviour, states, scenarios S1 to S9 (the page of a Conversation lists what was made and what was already there; the moments in order lead to their step; a use of something that existed is told apart; made and never used is told apart; the steps of a question name what they touch; a Conversation that touched nothing says so; a deleted Conversation keeps them; the export carries them; one view across Conversations; a flag by an agent; a flag by hand; removing a flag), design sources and "Status: planned (feat/study-resources)". Add the feature to `docs/modules/13-study/README.md`. Add the row `study-resources` to `ROADMAP.md` under Study, linked to issue #780, in the state the document's own rules give a feature being built, and its node in the graph after `assistant-study`. Amend ADR 0052 in place (dated note): flags also come from an agent through the connector and from a person by hand, with free kinds; the connector may write flags and reviews and nothing else; rules stay fixed and never use a model; no model runs on the server for Study.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `docs/modules/13-study/study-resources/brief.md` exists with the sections of the assistant-study brief and names issue #780.
2. `ROADMAP.md` has one row whose first cell holds `study-resources` and that links #780.
3. `docs/decisions/0052-*.md` says the connector writes flags and reviews.
4. `docs/modules/13-study/README.md` lists `study-resources`.

## Constraints

- English, plain words, no file names of this local workflow in repository documents.
- The roadmap row is written once here; the pull request of the feature later marks it Shipped (rule 21).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any code.
- Rows of `docs/design/05-pending.md`: already committed by the analyst.

## Definition of done

- Markdown links resolve.
- Nothing committed; the report lists the files touched.
