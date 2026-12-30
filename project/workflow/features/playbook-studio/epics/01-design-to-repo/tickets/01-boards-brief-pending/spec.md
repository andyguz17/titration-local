# Ticket 01 · Boards, brief and registry

Feature: `playbook-studio` · Epic: `01-design-to-repo` · Size: M · Depends on: none

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` (the feature brief) and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decisions 1 to 9, Givens, "Design gaps recorded")
- `AGENTS.md` (rules 1, 2, 3, 4, 9, 10)
- `.agents/skills/refine-canvas/SKILL.md` step 5 (reconcile, repo first), `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/design-brief/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md`
- The proposal, in `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/proposal/`: `build.py` (the reference for the exact markup of every change) and the folder `project/` with the ten generated boards (`Main`, `About-Ready`, `Published`, `Publish-Failed`, `Piece-Broken`, `Playbooks-Draft`, `Studio-Empty`, `Discard`, `Discard-Confirm`, `Source-Download`), `canvas.json` and `conversation-first.css`. Read the script for the markup, the boards for the result.
- The artboards the ticket changes or draws from, in `docs/design/mockups/conversation-first/project/`: `Studio.dc.html`, `Studio-Report.dc.html`, `Studio-Guide.dc.html`, `Studio-Guide-Answered.dc.html`, `Studio-Source.dc.html`, `Studio-About.dc.html`, `Studio-Try.dc.html`, `Playbooks.dc.html`, `Playbooks-Installed.dc.html`, `Playbooks-Update.dc.html`, `Playbooks-Empty.dc.html`, `Playbooks-Installing.dc.html`, `Playbooks-Install-Failed.dc.html`, `Playbooks-Unchecked.dc.html`
- `docs/design/mockups/conversation-first/gen/` (`patch_base.py`, `build_all.py`, `report_boards.py`, `library_boards.py`, `split.py`), `docs/design/mockups/README.md`, `docs/design/mockups/artboard-contract.md`, `docs/design/mockups/check_dc.py`
- `docs/design/03-artifacts.md` (row "Titration · conversation first"), `docs/design/05-pending.md` rows 226, 227, 235, 274, 295, 296, 297

## Requirement

Fold the confirmed proposal into the repo sources of the canvas "Titration · conversation first" and into the briefs. The boards are generated: change the generator in `gen/` (and, where a hand-written base board is the source, that base board through `patch_base.py`), then regenerate; never edit a generated `.dc.html` by hand. Pipeline order stays `patch_base.py` then `build_all.py`.

### 1. Boards

Final set: 98 boards (91 now plus 7 new files; no board is removed).

New boards, appended to the Playbooks row in this order (P15 to P21):

| # | File | Source in the proposal | Title in the canvas (after the letter and number) | Height |
|---|---|---|---|---|
| P15 | `Studio-Publish-Off.dc.html` | `Main.dc.html` | About with a question still open: Publish is off and says why; Who can install it is this Organization | 1180 |
| P16 | `Studio-Published.dc.html` | `Published.dc.html` | After Publish: published and installed in one step; the conversation leaves the studio (no line under the composer) | 1100 |
| P17 | `Studio-Publish-Failed.dc.html` | `Publish-Failed.dc.html` | Publish fails: nothing is published, the draft stays, Try again | 1180 |
| P18 | `Studio-Piece-Broken.dc.html` | `Piece-Broken.dc.html` | A piece that no longer runs: said on the piece, Publish off until it is fixed by asking | 1080 |
| P19 | `Playbooks-Draft.dc.html` | same name | Playbooks: the draft in the same list, marked Draft; Continue opens its conversation; New playbook is on | 900 |
| P20 | `Studio-Empty.dc.html` | same name | New playbook: a new conversation in the studio with only the Guide; the first analysis asked for becomes the first piece | 1000 |
| P21 | `Studio-Discard.dc.html` | `Discard-Confirm.dc.html` | Discard: the bin at the top right, pressed; the confirmation in place, under the header | 1100 |

Existing boards corrected (file names and numbers stay):

| File | Change | Source in the proposal |
|---|---|---|
| `Studio.dc.html` (P4), `Studio-Report.dc.html` (P5), `Studio-Guide.dc.html` (P6), `Studio-Guide-Answered.dc.html` (P7) | The bin (`aria-label="Discard this playbook"`, `title="Discard this playbook"`) directly before Close; the Try it tab `disabled` with `title="Comes with Try it"` | `common()` in `build.py` |
| `Studio-Source.dc.html` (P9) | The same two changes, and the quiet button `Download` with its icon at the right end of the file tabs | `Source-Download.dc.html` |
| `Studio-About.dc.html` (P10) | The same two changes, and the field "Who can install it" with the hint "A playbook made here is for this Organization." and the single line "Northgate Health"; the segmented control with "Only Northgate Health" / "Everyone on Titration" is gone | `About-Ready.dc.html` (equal to `Discard.dc.html`) |
| `Playbooks.dc.html` (P1), `Playbooks-Installed.dc.html` (P2), `Playbooks-Update.dc.html` (P3), `Playbooks-Empty.dc.html` (P11), `Playbooks-Installing.dc.html` (P12), `Playbooks-Install-Failed.dc.html` (P13), `Playbooks-Unchecked.dc.html` (P14) | New playbook is enabled (no `disabled`); the filter gains a fourth option after Available, `Drafts` with the count `0` (the page is the same in every state; `Playbooks-Draft` shows it with `1`) | the two matching substitutions of `Playbooks-Draft` in `build.py` |
| `Studio-Try.dc.html` (P8) | None. It belongs to `playbook-try-it` and stays byte-identical | none |

Rules:

1. Markup and copy are those of the proposal boards, character for character, except rules 2 to 4. The `<title>` of each new board is the proposal's.
2. The logo and orb path is the canvas's own, `/_blob/40a787114512d738234260d1987d682e`. The proposal's `/_blob/a329fba1ba72ff60fe5a24f6fff053cf` appears nowhere in the folder.
3. The proposal wrote some styles inline (`style="border-top:0;max-width:none"` on a note, the paddings of the confirmation, `margin-left:auto` on Download). Keep what the existing boards already do inline in the same way; a style used by more than one new board moves into `conversation-first.css` as a class. Tokens only, no hex. Every class a new board uses (`cv-req--note`, `cv-reqlink`, `cv-selfoot`, `cv-pill-btn--danger`, `cv-file--add`, `cv-state`, `cv-quietbtn`, `tag--accent`) already exists in `conversation-first.css` or the design-system bundle; add none without need.
4. The new boards are generated from the finished repo boards, as `build.py` did from `Studio-About`, `Studio`, `Studio-Source` and `Playbooks`: put the new code in `build_all.py` where the Studio and Playbooks boards are built, or in a module beside `report_boards.py` called from `build_all.py` before the canvas layout is written. The corrections of the table above are made where each board is drawn today (the Studio boards in `build_all.py`; `Playbooks.dc.html` is a hand-written base, corrected through `patch_base.py` or in the file itself, so that every derived Playbooks board inherits it).
5. `gen/split.py` `MODULES['playbooks']`: append `Studio-Publish-Off`, `Studio-Published`, `Studio-Publish-Failed`, `Studio-Piece-Broken`, `Playbooks-Draft`, `Studio-Empty`, `Studio-Discard` after `Playbooks-Unchecked`, in this order. `build_all.py`: a `titles` entry for each new board with the title of the table. Each generated board's root `min-height` and its `"height"` in the support script equal the height of the table. Row positions and notes in `canvas.json` come from `build_all.py` as for every row; `canvas.json` keeps `pages: []`.
6. Nothing else changes in any other board: every board outside the Playbooks row is byte-identical to today's, and so is `Studio-Try.dc.html`.
7. No board says "Everyone on Titration" and none says "template".

### 2. Briefs and registry (edit in place; rule 4: no copies, a Decision log row)

1. `docs/design/modules/12-playbooks/brief.md`: next version (v3). The header line names canvas version 66 and 21 artboards. A Decision log row dated 2026-12-09, v3, carrying the nine decisions of the "Decisions from the briefing" table of the feature folder's brief (published for this Organization only, no choice on screen; a draft lives in its conversation and on the Playbooks page as Draft with a Drafts filter and Continue, never in the Library; Download in Source and a pull request by hand; no Publish with a question open; New playbook opens a new conversation in the studio with only the Guide; a piece is removed by asking, refused when a report uses the analysis; Save as playbook keeps the same conversation; published and installed in one step, version 1.0.0, the conversation leaves the studio; Discard by asking or with the bin and a confirmation in place) and the givens that change the Summary (a report is always filled from an analysis, so a playbook with only a report does not exist and Publish needs an analysis; an Organization-made playbook is stored in titration for its Organization). In the same edit:
   - "Summary": the bullet on reports no longer says a playbook with only a report is allowed.
   - "Walkthrough and why": point 10 says who can install it is this Organization, with no choice; new points for P15 to P21, each with what the person sees and why; point 4 says Try it is drawn disabled until `playbook-try-it`; point 9 mentions Download.
   - "Patterns fixed here": the line "New playbook is drawn off until the studio exists" is replaced (New playbook is on); add: a draft is discarded with a bin beside Close and a confirmation in place; a notice in the studio is the same flat line as in the catalog; Publish that is off says why on the button and in About.
   - "Artboards": rows P15 to P21 with the files above.
   - "States": what is drawn now (Publish off, published, Publish failed, a piece that no longer runs, the draft on Playbooks, a new playbook with nothing yet, discarding) and what is not (pending rows 226, 295, 296, 297).
   - "Open items": rows 226, 237, 295, 296, 297 (227 and 235's playbook part are closed).
2. `docs/modules/12-playbooks/playbook-studio/brief.md`: "Design sources" lists the seven new boards; the Scope line "Publish: for this Organization, or for everyone on Titration" becomes Publish for this Organization, and Scope gains what the feature folder's brief has in scope and this one lacks (the Try it tab shown disabled, Download, drafts on the Playbooks page, Discard); the States table is brought in line (Empty: `Studio-Empty`; Error: `Studio-Publish-Failed` and `Studio-Piece-Broken`; Permission-limited: none, a playbook is for its Organization, rows 234 and 295; Loading and Unavailable: as the analysis panel, row 297); "Design gaps" keeps only what is still open (editing a published playbook, row 226; rows 295, 296, 297) and drops the decided ones.
3. `docs/design/03-artifacts.md`, row "Titration · conversation first": 98 artboards, "Playbooks P1–P21" with the other rows as they are; a new first changelog line "Version 66, 2026-12-09: ..." naming what changed (Playbooks P15 to P21 added; the Studio boards of a draft show the Discard bin and Try it disabled; About shows this Organization with no choice; Source has Download; New playbook is on and the Playbooks filter has Drafts; the other boards unchanged) and ending "The sources are folded and the check is clean; publishing this version to the canvas is owed." Version 65 stays below it. Do not write that the canvas is published. Update any other doc that states 91 boards (`grep -rn "91 " docs/design`).
4. `docs/design/05-pending.md`: rows 295, 296 and 297 already exist and rows 226, 227, 235 and 274 are already updated: add and change nothing there.

## Acceptance

1. `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` exits 0, says 98 boards, `order ok: True`, and every board line ends `OK`.
2. The project folder has the seven new files of the table; it has no `About-Ready.dc.html`, `Discard.dc.html`, `Discard-Confirm.dc.html`, `Source-Download.dc.html`, `Published.dc.html`, `Publish-Failed.dc.html` or `Piece-Broken.dc.html`.
3. No file under `docs/design/mockups/conversation-first` contains `Everyone on Titration` or `a329fba1ba72ff60fe5a24f6fff053cf`.
4. `aria-label="Discard this playbook"` is in `Studio`, `Studio-Report`, `Studio-Guide`, `Studio-Guide-Answered`, `Studio-Source`, `Studio-About`, `Studio-Publish-Off`, `Studio-Publish-Failed`, `Studio-Piece-Broken`, `Studio-Empty` and `Studio-Discard`, and not in `Studio-Published`; each of the eleven has `title="Comes with Try it"`.
5. `Studio-About.dc.html` contains `A playbook made here is for this Organization.`; `Studio-Source.dc.html` contains `Download`; `Studio-Discard.dc.html` contains `Discard this playbook?` and `The Guide and the working notes are deleted. The analyses and reports stay in this conversation.`; `Studio-Publish-Off.dc.html` contains `Publish is off: 1 question for you is still open in the Guide`; `Studio-Published.dc.html` contains `Published for Northgate Health and installed · version 1.0.0`; `Studio-Publish-Failed.dc.html` contains `Could not publish`; `Studio-Piece-Broken.dc.html` contains `This analysis no longer runs`; `Studio-Empty.dc.html` contains `No pieces yet`; `Playbooks-Draft.dc.html` contains `Draft, not published` and `Not published yet`.
6. No Playbooks board has New playbook disabled; each has the `Drafts` filter option.
7. A copy of `docs/design/mockups/conversation-first` regenerated with `patch_base.py` then `build_all.py` has a `project` folder equal to the committed one; a second run changes nothing.
8. `Studio-Try.dc.html` and every board outside the Playbooks row are not modified compared with `origin/main`.
9. `canvas.json` lists 98 boards, 21 of them in the row titled "Playbooks", and `pages` is an empty list.
10. The Playbooks module brief has a Decision log row dated 2026-12-09 with v3, an artboards table of 21 rows, and names each new board; it does not say "everyone on Titration" outside the Decision log.
11. The feature brief does not say "for everyone on Titration" and names `Studio-Empty`, `Studio-Publish-Failed` and `Studio-Piece-Broken`.
12. `03-artifacts.md` has "Version 66, 2026-12-09" and "98 artboards" and says publishing is owed.
13. `05-pending.md` has rows 295, 296 and 297 exactly once each.
14. Every file this ticket changes is under `docs/`.

## Constraints

- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping" in a board or a brief.
- Copy exactly as on the proposal boards; where a board's text disagrees with an existing honest wording of the product, the existing wording wins: report the difference in the five-line report, do not decide silently.
- No modals and no cards are drawn; the confirmation is in place, under the header.
- Follow the existing structure of the generator; no new dependency. Run the generators with `python3 -I` from the repo root.

## Out of scope

- Publishing "Titration · conversation first" and deleting the proposal canvas "Playbooks · proposal 2026-12-09": the implementer does neither. The orchestrator publishes the canvas after this ticket and deletes the proposal canvas.
- Touching the proposal folder under `.claude/`.
- Redrawing `Studio-Try` (it belongs to `playbook-try-it`).
- Adding or changing rows of `05-pending.md`, `ROADMAP.md`, ADRs (ADR 0038 is amended by `02-studio-and-draft/01-draft-store`), any code.
- Drawing the states of pending row 297 (the draft loading, the studio unavailable).

## Definition of done

- The check is clean and the generator gives the committed boards again.
- No dead code in the generator, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
