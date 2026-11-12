# Ticket 01 · Shell generator, artboards and documents for the sidebar's foot control

Feature: `shell-sidebar-collapse` · Epic: `01-design` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 3, 4, 5, 8, 9, 10, 13)
- `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md` (step 5), `.agents/skills/design-brief/SKILL.md`
- `docs/design/mockups/artboard-contract.md`, `docs/design/mockups/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/shell-sidebar-collapse/brief.md`, "Decisions from the briefing"
- `/home/andres/Helios/titration/.claude/workflow/features/shell-sidebar-collapse/proposal.py`: the confirmed drawing (functions `side_foot`, `tip`, the `PANEL` icon and the `.pp-toggle`, `.pp-tip` rules of `PP_CSS`). Ignore `side_brand`, `.pp-brandrow`, `.pp-icon` and the `'icon'` variant: dropped options.
- `docs/design/mockups/shell/build_shell.py`: `ICON`, `nav()`, `CSS`, `sidebar()`, `b_main()`, `b_dark()`, the Shortcuts board, the `files` dict and `cj['boards']`
- `docs/design/modules/00-shell/brief.md`: status and "Design:" lines, Walkthrough point 1, Keyboard shortcuts, Artboards table, Decision log
- `docs/design/01-design-system.md` ("Layout grid"), `docs/design/03-artifacts.md` (row "Titration Shell and Navigation")

## Requirement

Fold the confirmed proposal into the Shell sources and documents, repo first. The canvas itself is published by ticket 02.

1. **Generator** (`docs/design/mockups/shell/build_shell.py`):
   - `sidebar()` ends, in both widths, with the foot control: a hairline, then expanded one quiet row with the panel icon and the text "Collapse menu" (no key cap); collapsed the panel icon alone in a 48 px square with `aria-label="Expand menu"`. Bring the proposal's rules into the generator's own `CSS` under the generator's `sh-` prefix and the panel icon into `ICON`; no `pp-` class remains.
   - The menu entry reads "Transforms", not "Mappings".
   - `Shell-Dark-Rail.dc.html` (S2) draws the control hovered with the tooltip "Expand menu" and the key cap "⌘B".
   - Two new artboards: `Shell-Rail.dc.html` (light, collapsed, with the tooltip "Reports" drawn next to the Reports entry) and `Shell-Dark.dc.html` (dark, expanded). Place them on a new row directly under the first row, with frame titles in the style of "S1 Shell light"; move the rows below down so nothing overlaps.
   - The Shortcuts artboard lists "Collapse or expand the menu" with the keys ⌘ and B in its "Everywhere" group.
   - The Notifications artboard keeps its own static sidebar untouched.
2. **Regenerate** into a scratch root, validate with `check_dc.py`, and copy every generated `.dc.html` and `canvas.json` back into `docs/design/mockups/shell/` (22 artboards).
3. **Shell brief** (`docs/design/modules/00-shell/brief.md`), edited in place:
   - Walkthrough point 1: the four groups Work (Home, Analyses, Reports, CDS Hooks, Tasks), Data (Sources, Transforms, Monitoring), Explore (View definitions, FHIR SQL queries, FHIR SQL views), Manage (Admin); the two widths (295 and the 76 px rail of icons, entry names as tooltips, the brand reduced to the orb); the foot control and its copy; the sidebar changes only through that control or the shortcut, never by itself and never forced by a page; the choice is remembered in the browser.
   - Keyboard shortcuts: add Ctrl/⌘ B, "Collapse or expand the menu", everywhere except while typing in a text field (in the report editor it stays bold).
   - Artboards table: the two new artboards; S2's description mentions the control.
   - "Design:" line: canvas version 17, 22 artboards.
   - Decision log: one row dated 2026-11-11, version v19, carrying decisions 1 to 9 of the feature brief in prose (issue #100, decided with Andy on a proposal canvas and folded the same day; option next to the brand and the icon-only expanded variant dropped, and why).
4. **Design system page and contract**: in `docs/design/01-design-system.md` ("Layout grid") and `docs/design/mockups/artboard-contract.md`, replace the sentence saying the sidebar collapses to the rail inside an analysis or with the panel open by the rule decided: the person chooses the width with the sidebar's control or Ctrl/⌘ B and it is remembered. In the contract also correct the sidebar groups to Work / Data / Explore / Manage.
5. **Registry** (`docs/design/03-artifacts.md`, Shell row): 22 artboards, v17, and the dated line "2026-11-11: v17 adds the sidebar's foot control in four states (issue #100)".

## Acceptance

1. `docs/design/mockups/shell/` holds 22 `.dc.html` files, among them `Shell-Rail.dc.html` and `Shell-Dark.dc.html`, both registered in `canvas.json`.
2. `Main.dc.html` and `Shell-Dark.dc.html` contain "Collapse menu"; `Shell-Dark-Rail.dc.html` and `Shell-Rail.dc.html` contain `aria-label="Expand menu"`; `Shell-Dark-Rail.dc.html` contains the tooltip text "Expand menu" with "⌘B"; `Shell-Rail.dc.html` is a light artboard with a tooltip "Reports".
3. No Shell artboard has a menu entry labelled "Mappings"; none contains a `pp-` class.
4. `Shortcuts.dc.html` contains "Collapse or expand the menu".
5. `check_dc.py` exits 0 on the folder, and regenerating from the repo generator reproduces the committed artboards byte for byte.
6. The Shell brief has a Decision log row with `2026-11-11` and `v19`, its "Design:" line says version 17, and the text "Operate (CDS Hooks, Data)" is gone.
7. Neither `01-design-system.md` nor `artboard-contract.md` says the sidebar collapses inside an analysis.
8. The Shell row of `03-artifacts.md` says `v17` and `22 artboards`.

## Constraints

- English artboard copy; rule 9 vocabulary (Transforms, Assistant, Organization). Sentence case.
- Tokens only, no hex; every artboard links `ds/titration/tokens.css` and `ds/titration/components/bundle.css`; sample data Northgate Health.
- Dark artboards carry `data-theme="dark"` as the contract says. Tooltips carry `role="tooltip"` and are drawn outside the `<aside>` (it clips horizontally), as `proposal.py` does.
- No screenshots, no generated scratch output committed. Do not edit `docs/design/mockups/design-system/` (the foot control's rules live in the Shell generator's `CSS`).
- Follow the existing structure of the generator; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Publishing to the canvas or deleting the proposal canvas (ticket 02, the orchestrator).
- Regenerating any other module's canvas (pending row 188), the Notifications artboard's sidebar.
- `docs/modules/00-shell/` feature briefs, `packages/ui`, `apps/web`, `ROADMAP.md`.
- `docs/design/05-pending.md`: rows 187 and 188 are already committed on the branch.

## Definition of done

- `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/shell` exits 0.
- No dead code in the generator, no comment that repeats the code; the generator's header comment stays true.
- Nothing committed; the report lists the files touched.
