# Ticket 01 · No page with a button of its own

Feature: `ui-standard-buttons` · Epic: `04-pages` · Size: S · Depends on: `01-standard-button/02-button-sizes`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (whole file; lines 109 to 124 bind every change)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (Behaviour, States, Acceptance, Design gaps with the answers of 2026-12-15)
- `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/brief.md`, "Decisions from the briefing"
- `docs/design/mockups/conversation-first/gen/after_demo/standard.css` (the standard rule; its lines about backgrounds belong to `ui-two-tone-surfaces`)
- `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md` ("Work on it", fidelity, rules)
- `apps/web/src/pages/conversation/InPlaceText.tsx` (line 92: a bare button that looks like a field) and `apps/web/src/pages/analyses/AnalysisTitle.tsx` (line 73: a bare text button)
- `Button` with a `className` that changes geometry: `pages/cds-hooks/CdsHooksLanding.tsx` (153, 165, 174, 201), `pages/analyses/BlockOutputView.tsx` (110), `pages/analyses/FolderList.tsx` (43), `pages/playbooks/PlaybookDetail.tsx` (71), `pages/conversations/ConversationName.tsx` (84), `pages/sources/NewSource.tsx` (702), `pages/transforms/ManifestSetup.tsx` (368), `pages/transforms/TransformsLanding.tsx` (131)
- `.agents/skills/ui/SKILL.md` line 121 (the grep for hand-written interactive elements) and line 115 (a missing part is fixed in `packages/ui`)

## Requirement

The web composes and the library draws. The two buttons a page writes by hand (the text shown in place that opens its field, the title of an analysis that opens its rename) are drawn by a part of `@helios/ui`; where no part draws it, the part is added to the library with its story and test. Every `Button` of the web that forces a height, a padding, a text size, a weight or a disabled opacity through `className` uses a variant and a size of the library instead; a `className` that only places the button (a margin) stays. The grep of the `ui` skill for hand-written interactive elements returns nothing in `apps/web/src`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given any page of the web, when it is drawn, then every standard button has a height of the table (30, 28, 26; squares of 32, 28, 24), the link without a box and Send aside.
2. Given a saved analysis open from the Library, when the person double clicks its name, then the name becomes a field as before, and the field has 4 px corners.
3. Given the list of conversations, then the control beside the name of a conversation is a 24 px square or one of the other sizes of the table, not 22 px.
4. Given the checks of the web, then `pnpm --filter @titration/web check` and `test` are green.

## Constraints

- Behaviour stays: rename by double click, the text in place, every link.
- `packages/ui` is changed only to add a part the web needs, never to satisfy a check of the web (skill line 116).
- This feature changes corners, shadows, borders of floating pieces and button sizes. It never changes a fill, a background, a text, an action or a label (`ui-two-tone-surfaces` owns the fills).
- Colours and sizes only through the theme contract; no hex, no dark-mode override in a component (ADR 0012). The dark theme gets the same corner and shadow through the tokens.
- The avatar stays round. Pressed, focus and busy stay as `Button` has them today.
- AGENTS.md rule 2: find every caller, consumer, story, fixture and test of what you touch across `packages/ui` and `apps/web` before editing, and name what you checked in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Pages of the library's page kit.
- Restyling any control beyond replacing the hand-made element or the forced geometry.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tests guard rules, not today's markup: AGENTS.md rule 20).
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` and `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green. `pnpm --filter @helios/ui fidelity -- --all` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or tells what used to be.
- Nothing committed; the report lists the files touched.
