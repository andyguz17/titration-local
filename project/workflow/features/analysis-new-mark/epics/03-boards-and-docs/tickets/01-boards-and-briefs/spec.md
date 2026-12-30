# Ticket 01 · Board A9, the briefs and the pending rows

Feature: `analysis-new-mark` · Epic: `03-boards-and-docs` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 3, 4, 5, 8, 9, 10)
- `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md` (step 5, repo first), `.agents/skills/design-brief/SKILL.md`, `docs/design/mockups/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-new-mark/brief.md` (the decisions table)
- `docs/design/mockups/conversation-first/gen/build_all.py` (where `Artifact-Version-Auto` is drawn), `gen/after_demo/block5.py` (how A16 draws the mark and the count), `gen/patch_base.py`
- `docs/design/modules/02-analysis/brief.md` (points 9 and 16, the artboards table, the Decision log, the "Design:" line), `docs/design/03-artifacts.md` (row of "Titration · conversation first"), `docs/design/05-pending.md` (rows 262, 319, 320, 334, 335)
- `docs/modules/02-analysis/analysis-versions/brief.md`, `analysis-artifact/brief.md` (line 45), `analysis-new-mark/brief.md`

## Requirement

The boards and the documents say what the product now does.

## Acceptance

1. Board A9 (`Artifact-Version-Auto.dc.html`) draws the tag "New in version 2" (the number of the version it shows) with the classes A16 uses, and the count "1 new in this version" on the line under the header; the text "New in this version" as a tag is gone from it. The generator regenerates `project/` with no other difference, and `python -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first/project` exits 0.
2. The stylesheet no longer carries the rejected tinted option (`px-new-b`) nor the old orb mark rules (`cv-fresh`, `cv-forb`) if no board uses them.
3. `docs/modules/02-analysis/analysis-new-mark/reference/Artifact-Version-Auto.png` is rendered again from the board.
4. `analysis-versions/brief.md` and `analysis-artifact/brief.md` no longer describe the orb, the dots, the bar with Seen, Seen kept per person or the foot button as what the product does; they say the mark is the rule and the tag and point to `analysis-new-mark`.
5. `analysis-new-mark/brief.md` carries the decisions of the briefing in its Design gaps (a changed part carries the same mark, pending row 335; differing blocks that follow one another are one part; the click after the last part goes to the first; the count is a control, pending row 334).
6. `05-pending.md`: row 262 done with the date and this feature; row 319 without A9; row 320 without "2 new in this version" and the click after the last part; rows 334 and 335 unchanged.
7. The module brief `docs/design/modules/02-analysis/brief.md` has a Decision log row for these decisions and its "Design:" line and `03-artifacts.md` name the next canvas version with one dated line on what changed (A9 redrawn). They do not say the publish is owed: the orchestrator publishes right after this ticket's commit.

## Constraints

- Edit in place; no versioned copies. English everywhere. Vocabulary of AGENTS.md rule 9.
- Change the generator, then regenerate; never hand-edit a generated board.
- Reference pictures: `python -I -X utf8 docs/design/mockups/reference_shots.py analysis-new-mark`; with uv, `uv run --with playwright` and the Chromium at `~/.cache/ms-playwright/chromium_headless_shell-1248` as `executable_path` if the default browser build is missing.
- `ROADMAP.md` is not touched here; the committer moves it in the pull request.
- Do not publish or delete any canvas; the orchestrator does both.

## Out of scope

- Redrawing A18 for Take it out (row 319, another feature).
- Any product code.

## Definition of done

- `check_dc.py` exits 0 on the folder; regenerating gives no diff.
- No stale sentence about the orb mark, Seen or the foot button is left in the three briefs named.
- Nothing committed; the report lists the files touched.
