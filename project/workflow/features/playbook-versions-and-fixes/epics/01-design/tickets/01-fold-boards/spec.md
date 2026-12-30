# Ticket 01 · Fold the boards into the repo

Feature: `playbook-versions-and-fixes` · Epic: `01-design` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (decisions 1 to 15, "Design gaps recorded")
- `AGENTS.md` (rules 1, 2, 3, 4, 9, 10)
- `.agents/skills/refine-canvas/SKILL.md` step 5 (reconcile, repo first), `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/design-brief/SKILL.md`
- The proposal, in `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/proposal/`: `build.py` (the reference for the exact markup of every change; read it to the end, its last block replaces the first drawing of row A) and `project/` (eleven boards, `canvas.json` with the frame titles)
- `docs/design/mockups/conversation-first/gen/` (`patch_base.py`, `build_all.py`, `studio_boards.py`, `report_boards.py`, `split.py`), `docs/design/mockups/README.md`, `docs/design/mockups/artboard-contract.md`, `docs/design/mockups/check_dc.py`
- In `docs/design/mockups/conversation-first/project/`: `Studio`, `Studio-Report`, `Studio-About`, `Studio-Published`, `Studio-Empty`, `Playbooks-Installed`, `Attach-Uploading` (`.dc.html`) and `conversation-first.css`
- `docs/design/modules/12-playbooks/brief.md`, `docs/design/modules/01-conversation/brief.md`, `docs/design/03-artifacts.md` (row "Titration · conversation first"), `docs/design/05-pending.md` rows 226, 258 and the last row
- `docs/modules/12-playbooks/playbook-studio/brief.md`, `docs/modules/12-playbooks/playbook-update/brief.md`, `docs/modules/01-conversation/conversation-documents/brief.md`

## Requirement

Fold the decided proposal into the sources of the canvas "Titration · conversation first" and into the briefs. Boards are generated: change the generator in `gen/`, then regenerate with `patch_base.py` then `build_all.py`; never edit a generated `.dc.html` by hand.

### 1. Boards (98 today, 106 after)

| # | File | Proposal board | What it shows | Height |
|---|---|---|---|---|
| P4 | `Studio.dc.html` (replaced) | `Draft-Versions` | A draft says what it is and each piece its version | 1000 |
| P5 | `Studio-Report.dc.html` (replaced) | `Report-Figure` | A report piece draws its figure | 1240 |
| P16 | `Studio-Published.dc.html` (replaced) | none: rule 3 | After the first Publish the conversation stays the studio | 1100 |
| P20 | `Studio-Empty.dc.html` (replaced) | `Empty-Journey` | New playbook: the path and the three steps | 1080 |
| P22 | `Studio-Changed.dc.html` | `Main` | A published playbook changed: the next version, not published | 1000 |
| P23 | `Studio-Version-Menu.dc.html` | `Version-Menu` | The selector open | 1000 |
| P24 | `Studio-Republished.dc.html` | `Republished` | After Publish changes | 1000 |
| P25 | `Studio-Publish-Asking.dc.html` | `Publish-Asking` | The Assistant publishes when asked | 1000 |
| P26 | `Playbooks-Made-Here.dc.html` | `Playbooks-Open` | A playbook made here, with Open in the studio | 900 |
| P27 | `Studio-Add.dc.html` | `Add-Pressed` | Add pressed: the composer and two ways to start | 1000 |
| C22 | `Attach-Drop.dc.html` | `Drop-Column` | A file dragged over the conversation | 900 |
| C23 | `Attach-Paste.dc.html` | `Paste-Image` | A pasted screenshot as a chip | 900 |

Rules:

1. Markup and copy are the proposal boards', except rules 2 to 6. Canvas titles are the proposal's frame titles after their letter and number, with the new number in front. The proposal's `Main.dc.html` becomes `Studio-Changed`; the repo's `Main.dc.html` (C1, Start) is not touched. No proposal file name is added to the folder.
2. No bin (`Discard this playbook`) in the header of a published playbook: P16 and P22 to P25. The proposal drew it there; it goes.
3. `Studio-Published` keeps its view and thread, and changes to: the studio placeholder, no `Installed` tag in the header, and under the header the selector of `Republished` with `People get this version`, `Version 1.0.0`, the tag `Installed`, the note `First published`. Its title no longer says the conversation leaves the studio.
4. B1 holds on every board of a draft, from the shared helpers of the generator: the header reads `Playbook · draft, not published · will be version 1.0.0`, an analysis piece in the strip `Analysis · version 2`, a report piece `Report · version 1`, and the preview line, where a board draws it, `Version 2 · preview with Northgate Health data`. The Guide piece stays `Always`.
5. The orb path is the canvas's own (`/_blob/40a787114512d738234260d1987d682e`); the proposal's `a4661b092cfe33e06afb1efa000979d6` appears nowhere.
6. The proposal's `pp-` styles that the eleven boards use (`pp-changed`, `pp-what`, `pp-eyebrow`, `pp-journey`, `pp-j__*`, `pp-step*`, `pp-dropcol*` and their keyframes) move from the boards' inline `<style>` into `conversation-first.css` with the prefix `cv-` (`cv-changed`, `cv-what`, `cv-eyebrow`, `cv-journey`, `cv-j__*`, `cv-dropcol*`; `pp-step` becomes `cv-howto`, because `cv-step` exists; keyframes `cv-j-*`). The unused ones (`pp-drop`, `pp-drop__say`, `pp-row`, `pp-eg*`, `pp-next`) are not carried. Tokens only, no hex.
7. `gen/split.py`: P22 to P27 after `Studio-Discard`, C22 and C23 after `Main-Many`, in the order of the table. Each board's root `min-height` and support-script `"height"` equal the table's. `canvas.json` comes from `build_all.py` and keeps `pages: []`.
8. Every board of the Shell, Analysis, Report, Tasks and Library rows, and every existing Conversation board, is byte-identical to today's.

### 2. Briefs, pending and registry (edit in place; a Decision log row each)

1. `docs/design/modules/12-playbooks/brief.md`, v4: the Status and Design lines (version 67, 27 artboards); a Decision log row dated the day of the change with decisions 1 to 11 and 14 of the feature folder's brief, saying that decision 1 replaces (8) of v3; walkthrough points 4, 5, 16 and 20 rewritten and new points for P22 to P27, each with what the person sees and why; the artboards table with 27 rows; "Patterns fixed here": the version selector of a published playbook, one version published at a time, going back by publishing an earlier version, the bin only on a draft; States: decision 9 (saved work is its own copy) and decision 10 (a question that fits is answered by the playbook; a person's changed copy is used when opened from the Library); Agent interactions: publish again when asked; Open items: 226 as narrowed and the two new rows. Outside the Decision log nothing says the conversation leaves the studio.
2. `docs/design/modules/01-conversation/brief.md`, v5: Status and Design lines (version 67, 23 artboards), a walkthrough point for C22 and C23, the artboards table, a Decision log row with decisions 12 and 13, Open items with 258 as narrowed.
3. `docs/design/05-pending.md`: row 226 narrowed (editing a published playbook and going back for one the Organization made: decided, Playbooks brief v4; open only going back after updating a playbook Helios ships, with `playbook-update`); row 258 narrowed (drop and paste decided, Conversation brief v5; zoom, search and download open); two rows added at the end with the next free numbers: the selector while a publish of a published playbook runs or fails, built as `Studio-Publish-Failed`; a playbook Helios ships has no Open in the studio.
4. `docs/modules/12-playbooks/playbook-studio/brief.md` (Scope, Out, Design sources, Design gaps), `docs/modules/12-playbooks/playbook-update/brief.md` (the lines naming row 226 and publishing a new version) and `docs/modules/01-conversation/conversation-documents/brief.md` (the lines naming row 258) no longer say that editing a published playbook, or dropping and pasting, is out or undrawn; they name the brief version that decided it.
5. `docs/design/03-artifacts.md`: 106 artboards, `C1–C23`, `P1–P27`; a new first changelog line `Version 67, <date>: …` naming what changed and ending "The sources are folded and the check is clean; publishing this version to the canvas is owed." Version 66 stays below it.

## Acceptance

1. `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` exits 0, says 106 boards and `order ok: True`, every line `OK`.
2. The eight new files exist; no proposal file name was added; `Main.dc.html` is unchanged.
3. No file of the folder carries a `pp-` class or the proposal's orb path; the five published boards have no bin and each has the selector.
4. A copy of the folder regenerated with the two scripts equals the committed one; a second run changes nothing.
5. The two module briefs, the pending table, the three feature briefs and the registry say what section 2 lists.
6. Every file this ticket changes is under `docs/`; in the project folder only Studio, Playbooks, `Attach-Drop` and `Attach-Paste` boards, `canvas.json` and `conversation-first.css` change.

## Constraints

- Vocabulary of AGENTS.md rule 9; never "chat", "tenant", "template", "import", "sync", "mapping".
- No modals and no cards are drawn. Where a board's text disagrees with an honest existing wording of the product, report it in the five-line report; do not decide silently.
- Follow the existing structure of the generator; no new dependency. Run it with `python3 -I` from the repo root.

## Out of scope

- Publishing the canvas and deleting the proposal canvas: the orchestrator does both.
- Touching the proposal folder under `.claude/`, `ROADMAP.md`, ADRs, any code.
- Drawing the two states of the new pending rows.

## Definition of done

- The check is clean and the generator gives the committed boards again.
- No dead code in the generator, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
