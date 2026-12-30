# Ticket 02 · Places list component

Feature: `assistant-never-invent` · Epic: `01-where-i-looked` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/01-conversation/assistant-never-invent/brief.md` (Components, Acceptance)
- `docs/design/mockups/conversation-first/project/conversation-first.css` (rule `.px-checked`, lines 1273-1276), `Not-In-Data.dc.html` line 63 and `docs/modules/01-conversation/assistant-never-invent/reference/Not-In-Data.png`
- `packages/ui/src/components/source-line/` and `suggestions/` (conventions, stories, tests)

## Requirement

A component in `@helios/ui` draws the list "Where I looked": the label "Where I looked:" and a list with one row per place: a small grey check mark, the place's name and under it one smaller grey line; a hairline between rows. The list is a real list with the accessible name "Where the Assistant looked". It takes `places: {place, note}[]` and draws every one given; with none, it draws nothing. Rows are text, never links. It follows the board exactly; what a row says is the Assistant's.

## Acceptance

1. Given three places, it renders the label, a list of three items, each with the name and the note.
2. Given no places, it renders nothing.
3. The list has the accessible name "Where the Assistant looked".
4. A story shows the three example rows of C6 (Lab orders, Samples, Results) and one with a long note.
5. The component is exported from `@helios/ui`.

## Constraints

- Design tokens only, as the other components do; no new colours
- Tests cover structure (roles, text, count), never colours, borders or classes (no tests of looks)
- No example wording of an answer in the component

## Out of scope

- Fetching, storing or placing it in the answer (ticket 03)

## Definition of done

- `pnpm --filter @helios/ui check` and `test` green
- No dead code, no TODOs; nothing committed; the report lists the files touched
