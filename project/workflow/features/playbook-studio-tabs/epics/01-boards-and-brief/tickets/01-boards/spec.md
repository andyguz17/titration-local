# Ticket 01 · The boards of the studio

Feature: `playbook-studio-tabs` · Epic: `01-boards-and-brief` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- `.agents/skills/refine-canvas/SKILL.md` step 5, `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/mockups/artboard-contract.md`
- `docs/design/mockups/conversation-first/gen/after_demo/block1.py` (P5 to P12 and the `STICKY`), `gen/after_demo/block6.py`, `gen/version_boards.py` and `gen/studio_boards.py` (the kept boards), `gen/build_all.py`
- `docs/design/mockups/conversation-first/project/conversation-first.css`: `.px-tabs`, `.px-tab`, `.px-swpage`, `.cv-vpill`, `.cv-vmenu`, `.cv-vrow`

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

Change the generator in `docs/design/mockups/conversation-first/gen/`, never only the generated files.

1. **One number.** On every board of the Playbooks row and on `Loader-Studio`, the version control of a draft reads "Version 1.0.0 · draft" ("Version 1.1.0 · draft" where the board draws a published playbook that was changed) in place of "Version N" and of the tag "Not published". Once published it reads "Version 1.0.0". What the last change did and when stay beside it. The lines "Version N of the playbook" in the conversation go: the version line already says it.
2. **The line under the composer** of a draft never published reads "You are changing a playbook. People get your changes when you publish. Nothing here is saved to your Library."
3. **Three new boards**, at the end of the Playbooks row so no number moves:
   - `Studio-More-Open`: P6 with the list under "3 more" open: "Follow-up documented", "Send-out tests", "Results after seven days", each with the analysis icon, flat, 1 px border, 4 px corners.
   - `Studio-More-Picked`: after picking "Follow-up documented": it is the fourth tab and open, "Never resulted" is gone into the list, "3 more" and + stay, the panel shows that analysis.
   - `Studio-Draft-Changes`: a playbook on 1.0.0 that was changed, the version list open: "1.1.0 · draft" with its changes under it, newest first, each with what it did and when and no number; then "1.0.0 · published" with its date.
4. The `STICKY` of block 1 says these decisions in its own style and drops the sentences that count versions.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The artboard check exits 0 and says `order ok: True`, with three more boards than before the ticket and no new line that does not end `OK`.
2. No board of the studio holds "Version 2", "Version 3", "Version 4" or "Version 9", nor "its next version", nor "of the playbook</" as a version line.
3. The three new files exist and hold what is described above.
4. Running `gen/patch_base.py` then `gen/build_all.py` twice leaves no difference between the two runs.

## Constraints

- Rule 10: the boards draw these decisions and nothing more. Sample data is the boards' own.
- Boards of analyses and reports keep their own version numbers; only the playbook's change.
- The canvas is public: this ticket does not publish. The orchestrator does.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Redrawing the kept boards P14, P19 to P28 and P32 in the tab layout (pending row 307).
- The tag "New" of P5 (`analysis-new-mark`).

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- The artboard check is clean and the generator is idempotent.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
