# Ticket 04 · The controls of an analysis and a report

Feature: `ui-standard-buttons` · Epic: `02-library-controls` · Size: M · Depends on: `01-standard-button/02-button-sizes`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (whole file; lines 109 to 124 bind every change)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (Behaviour, States, Acceptance, Design gaps with the answers of 2026-12-15)
- `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/brief.md`, "Decisions from the briefing"
- `docs/design/mockups/conversation-first/gen/after_demo/standard.css` (the standard rule; its lines about backgrounds belong to `ui-two-tone-surfaces`)
- `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md` ("Work on it", fidelity, rules)
- `packages/ui/src/components/`: `artifact-panel/` (three hand-made 32 px buttons, disabled at another opacity), `version-line/`, `version-list/`, `used-in/`, `views-line/`, `piece-strip/`, `file-tabs/`, `toolbar/`, `selection-ask/` (a hard-coded 30 px), the chart's own buttons; `packages/ui/src/page/new-bar.tsx`, `new-below.tsx`, `new-mark.tsx`
- Reference boards A14 `Proposed` and R2 `Report-Parts`, and the Behaviour table of the feature brief

## Requirement

The controls around an analysis and a report follow the standard. In the header of an artifact, Export PDF, More, Close and Back are icon buttons of 32 px with a 1 px hairline border and 4 px corners, drawn by `Button`; disabled they are the same shape at the opacity of every disabled button. In a tight group (the foot of a preview) text buttons are 28 px and icon buttons 28 px squares without a border. Over a block of a report (Move up, Move down, Take out of the report) icon buttons are 24 px squares without a border. The version control is 28 px high with a hairline border and 4 px corners, and its border is accent while its menu is open. The strips, the tabs of files, the toolbar, the line of views, "used in" and the marks of what is new have 4 px corners and no shadow at the height they have today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given an analysis open on the right, then Export PDF, More and Close in its header are 32 by 32 px, with a 1 px border and 4 px corners.
2. Given the same analysis, then the version control is 28 px high with a 1 px border and 4 px corners, and with its menu open its border has the accent colour.
3. Given the same analysis, then no control of the panel has a corner over 4 px or a shadow.

## Constraints

- A hand-made button that has the standard look becomes `Button`; a control with its own look reads the corner from the tokens.
- Accessible names, tooltips and behaviour of every control stay.
- This feature changes corners, shadows, borders of floating pieces and button sizes. It never changes a fill, a background, a text, an action or a label (`ui-two-tone-surfaces` owns the fills).
- Colours and sizes only through the theme contract; no hex, no dark-mode override in a component (ADR 0012). The dark theme gets the same corner and shadow through the tokens.
- The avatar stays round. Pressed, focus and busy stay as `Button` has them today.
- AGENTS.md rule 2: find every caller, consumer, story, fixture and test of what you touch across `packages/ui` and `apps/web` before editing, and name what you checked in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The bar over a selection and the floating composer as places; their flatness is epic 03.
- The page of a report (its corner and shadow belong to `ui-two-tone-surfaces`).
- The folder tabs of the studio.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tests guard rules, not today's markup: AGENTS.md rule 20).
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green. `pnpm --filter @helios/ui fidelity -- --all` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or tells what used to be.
- Nothing committed; the report lists the files touched.
