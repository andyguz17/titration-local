# Ticket 01 · Boards for the menu, the two pages and the context bubble

Feature: `library-split-and-assistant-focus` · Epic: `01-design` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/refine-canvas/SKILL.md` (step 5: reconcile, repo first)
- `.agents/skills/mockup-artboards/SKILL.md`
- `docs/design/mockups/conversation-first/gen/` (`build_all.py`, `library_boards.py`, `patch_base.py`, `after_demo/common.py`, `split.py`)
- The approved proposal: `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/proposal/build.py` and `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/proposal/project/` (boards M1, M2, M4 and C1, C3 are approved; M3 and C2 were rejected)
- `docs/design/mockups/check_dc.py`

## Requirement

Change the generator (not hand-edited `.dc.html` files) so that a full regeneration of `docs/design/mockups/conversation-first/project/` draws:

- The menu of option A on every board that draws the sidebar: New conversation (button), Search (disabled look, as today), Playbooks, Reports, Analyses, Tasks; foot Data and Admin unchanged. Reports and Analyses use the report and analysis kind icons used elsewhere on the boards. The current item is marked on the Analyses and Reports boards.
- The ten `Library*.dc.html` boards become `Analyses.dc.html`, `Analyses-By-Date.dc.html`, `Analyses-Folded.dc.html`, `Analyses-Empty.dc.html`, `Analyses-No-Result.dc.html`, `Analyses-Loading.dc.html`, `Analyses-Error.dc.html`, `Reports.dc.html`, `Reports-Empty.dc.html` and a new `Reports-Of-One-Analysis.dc.html` (M4: the Reports search filled with an analysis name). The old `Library.dc.html` source board used by `after_demo` may stay as a frozen base under `gen/after_demo/base/` but no published board is named Library. Page head: "Analyses" with lede "Every analysis you and your team saved." and "Reports" with lede "Every report you and your team made, each with the analysis it was made from."; no tabs; search labels "Search the analyses" / "Search the reports".
- Every other board that says "Library" in visible copy uses the new words: "Save" for the button that was "Save to Library", "See it in Analyses", and so on (boards `Artifact-FromLibrary`, `Report-From-Library`, `Artifact-Saved`, `Saved-*`, `Save-Name-Taken`, `Start-*`, `Playbooks-*` included). Board files whose name contains Library are renamed (`Artifact-From-Analyses.dc.html`, `Report-From-Analyses.dc.html`).
- The context bubble of proposal C1 (look A, CSS `.pz-ctx` in the proposal, renamed to a `cv-` class in `conversation-first.css`) on every board whose composer has something open on the right (Artifact-*, Report-*, Studio-*, Document-*, Options-*, Preview-*, Proposed-*), reading "On <the open item's name>" with its kind icon; and "On the conversation" with the conversation icon on conversation boards with nothing open on the right (not on Start).
- `canvas.json` lists every board, with titles, and no entry for a removed file.

## Acceptance

1. `python3 docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` passes.
2. Running the generator twice gives no diff.
3. No file under `docs/design/mockups/conversation-first/project/` contains the word Library in visible text (an attribute such as a CSS class name `cv-lib` is allowed).
4. Every board with the sidebar draws the six items in the order of option A.
5. The bubble is present on the boards listed above and absent from Start boards.

## Constraints

- Boards are generated, never hand-patched; keep the existing generator structure.
- Copy in English. Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization; never chat, mapping, import, sync. The word Library never appears in what a person or the Assistant reads.
- Do not publish the canvas: the orchestrator does it.
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Publishing the canvas or deleting the proposal canvas.
- Any change to `apps/` or `services/`.

## Definition of done

- `check_dc.py` passes; the regeneration is idempotent.
- Nothing committed; the report lists the files touched and every board renamed or removed.
