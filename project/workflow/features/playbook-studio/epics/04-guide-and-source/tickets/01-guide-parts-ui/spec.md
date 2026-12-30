# Ticket 01 · The parts of the Guide

Feature: `playbook-studio` · Epic: `04-guide-and-source` · Size: M · Depends on: none

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decision 4, Givens: the Guide is not edited by hand; "Changed" marks what the last turn changed)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/ui/SKILL.md` (the component table; how a part is added to the library)
- `docs/design/modules/12-playbooks/brief.md` ("Patterns fixed here": a question for the expert is marked in place)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Studio-Guide.dc.html`, `Studio-Guide-Answered.dc.html`
- `packages/ui/README.md`, `packages/ui/src/index.ts`
- Parts to imitate in structure, story and test: `packages/ui/src/components/section/`, `packages/ui/src/components/requirement-line/`, `packages/ui/src/components/badge/`, `packages/ui/src/components/facts/`

## Requirement

Three new parts of `@helios/ui`, in `packages/ui/src/components/guide-section/` (`guide-section.tsx`, `guide-section.stories.tsx`, `guide-section.test.tsx`), exported from `packages/ui/src/index.ts`. They draw the Guide as the two artboards draw it and know nothing of the web or of the service.

1. `GuideSection` is one section of the Guide: a heading with its `title` (`When to use it`, `Definitions`, …) and, at the right of the heading, its status text. It takes `title`, `status` (the text, given by the caller, such as `Written from the analysis`, `2 questions for you`, `Answered by you`) and `tone`: `settled` (written from the pieces or answered: the quiet ok look of the artboard), or `waiting` (questions open: the attention look of the artboard). The body is its children. The section is a region named by its title.
2. `GuideEntry` is one entry of a section: an optional `term` in the strong face (`Pending test`, `Cancelled orders`) and its text as children. Without a term it is a plain line or list item, as `When to use it` draws its questions.
3. `GuideQuestion` is the question for the expert marked in place, inside an entry: it reads `Question for you: ` followed by its children, in the attention look of the artboard, on its own line under the entry's text. The words `Question for you:` are part of the part, not passed by the caller.
4. `ChangedMark` is the small mark reading `Changed`, drawn beside the term (or at the start of an entry without a term) as `Studio-Guide-Answered.dc.html` draws it. It is text, not colour alone, and is read by a screen reader.
5. Nothing in these parts is a control: no button, no field, no link. The Guide is read-only (it changes by asking).
6. The story file shows: a section written from the pieces (`settled`); a section with two questions (`waiting`) holding entries with terms and two `GuideQuestion`; a section answered by the expert with two entries carrying `ChangedMark`; a section of examples (entries without terms). Light and dark come from the theme.
7. `.agents/skills/ui/SKILL.md` gains rows for the Guide section, the question in place and the Changed mark in its component table, and `packages/ui/README.md` lists the parts where it lists the others.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `pnpm --filter @helios/ui check`, `test` and `build` are green.
2. The folder `packages/ui/src/components/guide-section/` holds `guide-section.tsx`, `guide-section.stories.tsx` and `guide-section.test.tsx`; `packages/ui/src/index.ts` exports it; `GuideSection`, `GuideEntry`, `GuideQuestion` and `ChangedMark` are exported names.
3. The tests cover: the title and the status text of a section in both tones; an entry with and without a term; the question reading `Question for you: <text>`; the `Changed` text; that no part renders a button or a field.
4. The story file holds the four stories of point 6.
5. The component table of `.agents/skills/ui/SKILL.md` names `GuideSection`, `GuideQuestion` and `ChangedMark`.

## Constraints

- Colours, sizes and type only through the theme contract: no hex. Light and dark from the theme. The two tones never rely on colour alone: the status text says it.
- No card, no modal, no popover. A section is a heading and its lines, not a box with a shadow.
- The status text is the caller's: the part fixes no list of statuses, so the web chooses the honest wording.
- Vocabulary of AGENTS.md rule 9: Guide, Assistant, playbook; never "template", "chat", "import", "sync", "mapping".
- `ChangedMark` is not the mark of a new component of `analysis-versions` (the Assistant's orb); the orb is not reused or restyled here.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Using the parts in the web (ticket `03-guide-view`).
- The note above the Guide and the foot line with `See them in Source` (the web composes them from existing parts).
- Answering a question from the Guide: answers are given in the Conversation.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; `pnpm --filter @helios/ui build` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets (the parts log nothing).
- Nothing committed; the report lists the files touched.
