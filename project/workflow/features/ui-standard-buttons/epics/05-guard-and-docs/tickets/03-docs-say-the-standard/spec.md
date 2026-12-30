# Ticket 03 · The documents say the standard

Feature: `ui-standard-buttons` · Epic: `05-guard-and-docs` · Size: S · Depends on: `01-standard-button/02-button-sizes`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (whole file; lines 109 to 124 bind every change)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (Behaviour, States, Acceptance, Design gaps with the answers of 2026-12-15)
- `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/brief.md`, "Decisions from the briefing"
- `docs/design/mockups/conversation-first/gen/after_demo/standard.css` (the standard rule; its lines about backgrounds belong to `ui-two-tone-surfaces`)
- `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md` ("Work on it", fidelity, rules)
- `.agents/skills/ui/SKILL.md` line 55 (the Button row of the component table) and the section "What the library enforces"
- `packages/ui/README.md`
- `docs/design/05-pending.md` rows 58, 312, 334, 335, 336 (the file's own format and status words)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (the section "What changes in `packages/ui` today") and `docs/design/modules/00-shell/brief.md` line 26
- `AGENTS.md` rules 3 and 13

## Requirement

The documents an agent or a person reads before touching a button say what is true after this feature. The Button row of the `ui` skill names the variants and the six sizes with the place of each, and says the icon button is a square and the avatar the one circle. The library README says the same where it names Button. Pending row 312 records that the button part of the standard is in the design system files and in `packages/ui` (the surfaces part stays open with `ui-two-tone-surfaces`); row 58 no longer lists Button sizes that do not exist. The feature brief's list of what `packages/ui` has "today" is replaced by what it has now. Each fact is written in one place and linked from the others.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the `ui` skill, when a person reads the Button row, then it names 30, 28 and 26 px for text and 32, 28 and 24 px for icons and no other size.
2. Given `docs/design/05-pending.md`, then row 312 says the button standard is in the design system and the library, with the date, and rows 334 to 336 are present.
3. Given the docs of the repository, then no document states that the corner of a button is 9 px.

## Constraints

- English, plain words, no history of what the button used to be beyond the pending rows' own record (AGENTS.md rule 13).
- `ROADMAP.md` is not edited here: the committer moves it once in the pull request (AGENTS.md rule 21).
- This feature changes corners, shadows, borders of floating pieces and button sizes. It never changes a fill, a background, a text, an action or a label (`ui-two-tone-surfaces` owns the fills).
- Colours and sizes only through the theme contract; no hex, no dark-mode override in a component (ADR 0012). The dark theme gets the same corner and shadow through the tokens.
- The avatar stays round. Pressed, focus and busy stay as `Button` has them today.
- AGENTS.md rule 2: find every caller, consumer, story, fixture and test of what you touch across `packages/ui` and `apps/web` before editing, and name what you checked in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any code.
- The boards and the canvas.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tests guard rules, not today's markup: AGENTS.md rule 20).
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green. `pnpm --filter @helios/ui fidelity -- --all` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or tells what used to be.
- Nothing committed; the report lists the files touched.
