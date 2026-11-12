# Ticket 02 · The design records "Add block" alone at the foot of the list

Feature: `health-version-and-fixes` · Epic: `02-add-block` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 16)
- `.agents/skills/mockup-artboards/SKILL.md` (how artboards are generated and checked; nothing is edited in a `.dc.html` by hand)
- `docs/design/modules/02-analysis/brief.md`, point 4 (Editor: "Add block and Ask to add"), the Artboards table and the Decision log (format of the v7 row)
- `docs/design/mockups/analysis/build_analysis.py` (`BLOCK_ADD`, the `an-edadd` foot in the editor list builder around line 1016, the `empty` branch)
- `ROADMAP.md` ("How this document is kept"; the `#42` line in Next › 0 is moved by the orchestrator once the pull request number is known, not by this ticket)

## Requirement

The Analysis design says what was decided in this feature's briefing: the foot of the Blocks list holds one button, "Add block", which opens the five types and appends after the last block; "Ask to add" is not at the foot (adding with the Assistant happens in the Assistant and in the block head). The artboard generator draws one button in the list foot, every Analysis artboard is regenerated, point 4 of the brief reads accordingly, and the Decision log gains a row dated 2026-11-09, version v8, that names issue #42 and the reason.

## Acceptance

1. Given the regenerated artboards, when `Workbook-Editor.dc.html` (and every other artboard that draws the editor list) is read, then the `an-edadd` foot contains one button, "Add block", and no "Ask to add"; the "Ask to add" of the block head is still drawn.
2. Given `docs/design/modules/02-analysis/brief.md`, when point 4 is read, then the block list "ends with Add block" and the Decision log has a `2026-11-09 | v8` row recording the decision and #42.
3. Running the generator again produces no diff.

## Constraints

- Edit the generator and the brief only; never a generated `.dc.html` by hand.
- Keep the brief's version numbering (v7 is the last row today) and the Decision log row format.
- Nothing else in the artboards changes; the diff of the regenerated files is limited to the list foot.

## Out of scope

- Any code in `apps/web`.
- Pending rows in `docs/design/05-pending.md` (none raised).
- ROADMAP.md (orchestrator, see the brief's notes).

## Definition of done

- The artboards regenerate with no diff on a second run; the repo's artboard check (see the skill) passes for `docs/design/mockups/analysis`.
- Nothing committed; the report lists the files touched.
