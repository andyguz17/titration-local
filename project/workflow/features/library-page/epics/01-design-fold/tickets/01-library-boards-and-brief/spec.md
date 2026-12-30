# Ticket 01 · Library boards and brief

Feature: `library-page` · Epic: `01-design-fold` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 4, 9, 10)
- `/home/andres/Helios/titration/.claude/workflow/features/library-page/brief.md`, "Decisions from the briefing" (row 14 is the confirmed change list) and the copy list
- `.agents/skills/refine-canvas/SKILL.md` step 5, `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/design-brief/SKILL.md`
- `docs/design/mockups/conversation-first/gen/patch_base.py`, `gen/build_all.py`, `docs/design/mockups/artboard-contract.md`
- `/home/andres/Helios/titration/.claude/workflow/features/library-page/proposal/` (`build.py` and the eight proposal boards: the exact markup and copy to fold)
- `docs/design/modules/11-library/brief.md`, `docs/design/03-artifacts.md`, `docs/design/05-pending.md` rows 214, 284-287

## Requirement

Fold the confirmed changes into the repo sources of the canvas "Titration · conversation first" and into the Library brief:

1. `Library.dc.html` (L1) is generated as proposal `Library-Status-A` with no order control (`Library-Order-A`): columns Name, Data, Owner, Updated; four analysis rows, no report row; All 4, Analyses 4; Reports disabled with no count. Keep the original logo blob url of the canvas, not the proposal's.
2. Four new boards after L2 in the Library row: `Library-Empty.dc.html` (L3), `Library-No-Result.dc.html` (L4), `Library-Loading.dc.html` (L5), `Library-Error.dc.html` (L6), as in the proposal, registered in `canvas.json` with titles and positions in the Library row; widen the Library title note.
3. `Artifact-FromLibrary.dc.html` (L2) is not redrawn.
4. `docs/design/modules/11-library/brief.md`: next version; artboards table, States, Patterns and walkthrough updated; a Decision log row dated 2026-12-07 carrying decisions 1 to 13 of the feature brief (what is listed, suggestions come from the answer that made the newest version and may be absent, no Status column, no order control, Reports disabled, the four states, Data rule, opening at `/library/<id>`).
5. `docs/design/05-pending.md`: row 214 says the Library part is closed 2026-12-07 (Library brief version, boards L3-L6); rows 284-287 stay open.
6. `docs/design/03-artifacts.md`: the canvas row counts 82 artboards with Library L1-L6, and a dated line says what this version changed. Do not claim the canvas is republished; write that the publication is owed.
7. `docs/modules/11-library/library-page/brief.md`: "Design gaps" and "States" point at the new boards.

## Acceptance

1. `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` (or the folder form the skill names) ends clean and lists 82 boards including the four new files.
2. `Library.dc.html` contains no `<th>Status</th>`, no "Updated, newest first", no "Report ·", and contains `disabled>Reports`.
3. Running the generator again leaves `git status` without changes under `docs/design/mockups/conversation-first/project/`.
4. The Library brief has a Decision log row dated 2026-12-07 and lists six artboards.

## Constraints

- Change the generator, never only the generated files.
- Copy exactly as in the feature brief; vocabulary of AGENTS.md rule 9.
- Tokens only, no hex.

## Out of scope

- Publishing to any canvas (the analyst does it after `/execute`).
- Any other module's boards.

## Definition of done

- The artboard check is clean; the generator is idempotent.
- No dead code, no TODOs.
- Nothing committed; the report lists the files touched.
