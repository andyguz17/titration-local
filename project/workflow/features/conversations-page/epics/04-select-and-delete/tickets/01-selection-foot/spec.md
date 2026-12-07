# Ticket 01 · The line at the foot for selected rows

Feature: `conversations-page` · Epic: `04-select-and-delete` · Size: S · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` (decisions 7 and 10)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Procedure for a UI change", "Component library", "Checks")
- `docs/decisions/0012-helios-ui-component-library.md` (the fidelity check)
- `docs/design/modules/00-shell/brief.md` ("Walkthrough and why" point 6, "Patterns fixed here")
- `docs/design/mockups/conversation-first/project/Conversations-Delete.dc.html` (S2), `Conversations-Delete-One.dc.html` (S5), `Conversations-Delete-Failed.dc.html` (S6) and the section of 2026-11-23 in `conversation-first.css` (`.cv-selfoot`, `.cv-selfoot__fail`)
- `packages/ui/src/components/notice-bar/` and `packages/ui/src/components/topbar/` (component, story and test as the examples to follow), `packages/ui/src/components/button/`, `packages/ui/src/index.ts`, `packages/ui/README.md`

## Requirement

`@helios/ui` gains the line that sits at the foot of a page while rows are selected, as the three artboards draw it: under a hairline, on the page's background, with no box, no shadow and no tint. At the left the count in strong text ("1 selected", "2 selected") and after it a sentence in muted text; at the right the actions the page gives it (in the artboards Cancel, then Delete in the danger style with the trash icon), 32 px high. The line is a group with an accessible name given by the page.

A second look of the sentence: its first part in the danger colour and the rest muted, as in the failed delete ("The conversations could not be deleted." in danger, " Nothing was removed." muted).

The piece draws the line; where the page puts it and what the actions do belong to the page.

## Acceptance

1. The catalog has the story "Components/Selection foot" with `Default`: a group named "For the selected conversations" holding "2 selected", "Deleted conversations cannot be brought back. What they saved stays in the Library.", and the buttons "Cancel" and "Delete", in that order.
2. A story `One` shows "1 selected" with the same sentence and buttons.
3. A story `Failed` shows "2 selected", then "The conversations could not be deleted." in the danger colour followed by "Nothing was removed." in the muted colour, and the same buttons.
4. The count never wraps; the sentence takes the room between the count and the actions.
5. The piece is exported from the package's entry and present in the built package.

## Constraints

- One new piece; nothing existing is restyled. Tokens only, no hex; light and dark from the theme.
- The texts above live in the stories and in the page that uses the piece, not inside the piece.
- The fidelity check of ADR 0012 applies as the ui skill describes; if the design system has no preview for this line, the report says so and the story marks the piece as built from the artboards.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change in `apps/web`. Keeping the line in view while a list scrolls (the page does it, ticket 02). Selecting rows.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; `packages/ui/src/components/selection-foot/selection-foot.test.tsx` exists and covers acceptance 1 to 3.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @helios/ui build` and the fidelity run are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
