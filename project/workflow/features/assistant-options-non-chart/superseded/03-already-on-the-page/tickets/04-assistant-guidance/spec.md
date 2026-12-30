# Ticket 04 · What the Assistant is told about choices that are not charts

Feature: `assistant-options-non-chart` · Epic: `03-already-on-the-page` · Size: S · Depends on: `03-already-on-the-page/01-offer-on-the-page`

## Read first

- `AGENTS.md` (rules 1, 9, 13, 21: the Assistant gets tools, data, context and guidelines; its answers are its own)
- `docs/working-on-a-feature.md` (rule 6)
- `docs/modules/02-analysis/assistant-options-non-chart/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` (decisions 1, 3, 4, 12, 14, "The contract of a choice")
- `services/assistant/.agent/README.md`, `services/assistant/.agent/agents/assistant.md` (the line on open and precise requests)
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md` (section "Options", the kit table)
- `services/assistant/src/conversation/tools/offer-options.ts` (the tool description, the notes given after a choice)

## Requirement

The guidance the Assistant reads covers a choice that is not a chart, as guidelines and never as a script:

- An option stands for any change of the page. It is drawn when there is something to draw; otherwise it is a name and one line (`drawn: false`).
- When an open request is about what the page already has some of (the board's example is what the page lets the person choose at its top), the Assistant reads the page first and offers what it has today as `onPage`, beside what the data allows as new and what it cannot support as not possible.
- The line of an option says what it holds with a fact read from the person's data, never estimated; the product adds "On the page today" or "New" itself, so the line does not repeat it.
- After the choice the page ends with exactly what stays and what is new, and what leaves is removed, in one change (one version), and every figure follows what the page then lets the person choose.
- A precise request is done as asked, with no options (unchanged).

The section "Options" of the skill no longer says every option is one block of the page.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The skill's "Options" section names options that are not drawn and options that are on the page, with the fields `drawn` and `onPage`.
2. It says the page is read before offering what it has, that facts come from the data, and that after the choice the page has exactly what was chosen in one change.
3. No sentence fixes the Assistant's wording, format or length of an answer or of an option's text.
4. With the stack up, asking "I want to be able to filter this" on a page that has one choice at its top brings a block whose options include that choice ticked.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The product never knows what is being chosen: no code, test name, type or text says "filter" or "control". Filters are only the example the board draws.
- No mocked data, no example values and no compared or sent magic strings in product code (a typed field decides, never a word inside a text).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Guidelines, not scripts: no example answer to copy, no fixed heading or line for a choice.

## Out of scope

- Any change to tools, schemas or product code.
- Guidance for sections as a separate case.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
