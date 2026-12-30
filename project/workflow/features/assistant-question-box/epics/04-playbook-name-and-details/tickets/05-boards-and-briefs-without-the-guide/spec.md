# Ticket 05 · Boards, briefs and ADR corrected: the Guide is not shown in Details

Feature: `assistant-question-box` · Epic: `04-playbook-name-and-details` · Size: S · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md` (decisions 3 to 7, L1 to L14): the source of every correction
- `docs/design/05-pending.md` rows 361 to 366
- `AGENTS.md` (rules 1, 9, 10, 13, 21)
- `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/mockups/artboard-contract.md`, `docs/design/mockups/README.md`
- `docs/design/mockups/conversation-first/project/Studio-Details.dc.html` (P8), its generator under `docs/design/mockups/conversation-first/gen/after_demo/block1.py` (the board and its `STICKY`, lines near 149 and 166)
- `docs/design/mockups/reference_shots.py`
- `docs/design/03-artifacts.md` (how a published canvas version is recorded)
- `docs/decisions/0038-playbooks-as-files-in-titration.md` (the amendment of 2026-12-11)
- `docs/design/modules/12-playbooks/brief.md` (point 8 and the table row of P8), `docs/design/modules/01-conversation/brief.md` (lines 53 and 65, the own-answer field)
- The five feature briefs under `docs/modules/` named in the workflow brief

## Requirement

Bring the design sources in line with what the owner decided on 2026-12-17. Docs and boards only; no product code.

- Board P8 `Studio-Details`: the field "Guide for the Assistant", "Read the whole Guide" and "2 assumed by the Assistant. It asks you when you publish." are gone; the board draws Details as it is built. Its `STICKY` says the Guide is written and kept by the Assistant, is not shown in Details and is read in Source. Changed in the generator, regenerated, never edited by hand in the output only.
- The reference picture `docs/modules/12-playbooks/playbook-auto-name-and-details/reference/Studio-Details.png` regenerated from the corrected board.
- `playbook-auto-name-and-details/brief.md`: Outcome, Scope, Behaviour, Acceptance and Design gaps follow decisions 5, 6, 7, L10, L11, L12 (Details unchanged; no marks; lines in the turn's list; Save as playbook starts a turn).
- `playbook-publish-asks/brief.md`: questions are about what the person sees, never the Guide (decision 6); nothing in Details counts assumptions; L13 and L14.
- `assistant-question-box/brief.md`: decision 3 (where "Something else…" shows), L1, L2, L3; the matching design gaps removed.
- `assistant-opens-saved/brief.md` and `assistant-asks-which-saved/brief.md`: L4 to L9; the matching design gaps removed.
- Module briefs `docs/design/modules/12-playbooks/brief.md` and `01-conversation/brief.md` say the same as the feature briefs.
- ADR 0038: its amendment of 2026-12-11 ("the Guide lives in Details") is amended with the date 2026-12-17 and the reason; the ADR's history is kept, not rewritten.
- The canvas "Titration · conversation first" republished with the corrected board and the new version recorded in `docs/design/03-artifacts.md`.
- Pending row 361 set to done with the date and where it landed; rows 362 to 366 stay open.

## Acceptance

1. `Studio-Details.dc.html` holds none of "Guide for the Assistant", "Read the whole Guide", "assumed by the Assistant".
2. `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` exits 0.
3. The reference picture is newer than the board file and shows no Guide field.
4. No brief under `docs/modules/` or `docs/design/modules/` still says the Guide is shown in Details or that Details marks assumptions.
5. ADR 0038 carries an amendment dated 2026-12-17.
6. `docs/design/03-artifacts.md` records a canvas version published on or after 2026-12-17 that names P8.
7. Row 361 of `docs/design/05-pending.md` is done.

## Constraints

- English. Vocabulary of AGENTS.md rule 9. A board's sample answer of the Assistant is an example, never a rule.
- Generated artboards: after regenerating, grep the output for the change before publishing; notes stay outside the artboard.
- Only P8 is redrawn here. P9, P21 and A25 stay as they are, with rows 363 and 366 open.
- No brief gains a rule about the Assistant's wording.
- Follow the existing structure of the docs; do not introduce a new pattern without stating it in the report.

## Out of scope

- Any file under `apps/`, `services/`, `packages/`.
- `ROADMAP.md`: it moves once, in the feature's pull request.

## Definition of done

- The acceptance checks pass; every relative link in the changed docs resolves.
- No dead text, no "TODO", no note that repeats what a brief already says.
- Nothing committed; the report lists the files touched and the canvas version published.
