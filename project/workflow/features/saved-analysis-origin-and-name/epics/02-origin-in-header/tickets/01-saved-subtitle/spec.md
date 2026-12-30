# Ticket 01 · The subtitle of a saved analysis

Feature: `saved-analysis-origin-and-name` · Epic: `02-origin-in-header` · Size: M · Depends on: `01-rename-boards/01-draw-rename-states`

## Read first

- `docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md` (the feature brief; Behaviour, States, Acceptance)
- `/home/andres/Helios/titration/.claude/workflow/features/saved-analysis-origin-and-name/brief.md`, "Decisions from the briefing"
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/conversation/savedSubtitle.ts`, `AnalysisPanel.tsx` (`ReadyHeader`), `ArtifactPanelParts.tsx` (`ArtifactPanelHeader`), `ReportPanel.tsx` lines 24-41 (the playbook link of a report)
- Tests that pin today's words: `apps/web/src/shell/ConversationAnalysisPanel.test.tsx`, `apps/web/src/shell/LibraryAnalysis.test.tsx`
- Boards: `Saved-Opened.dc.html` (A24), `Options.dc.html` (A20), and the boards of epic 01

## Requirement

The subtitle of the analysis header, from the analysis the page already holds (`inLibrary`, `origin.kind`, `origin.name`, `origin.version`, its version number):

| State | Subtitle |
|---|---|
| Saved, from a playbook, on a version after its first | Analysis · saved in the Library · started from the playbook <name> <version>, changed here |
| Saved, from a playbook, on its first version | Analysis · saved in the Library · started from the playbook <name> <version> |
| Saved, no playbook | Analysis · saved in the Library · made by the Assistant, no playbook |
| Draft, from a playbook | Analysis · draft, not saved yet · from the playbook <name> |
| Draft, no playbook | Analysis · draft, not saved yet · made by the Assistant, no playbook |

`<name>` is a link to the Playbooks page, the one the report's subtitle uses, in the draft and in the saved state; `<version>` follows it in plain text.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a saved analysis from the playbook X 1.0.0 on version 2, the header's subtitle is exactly "Analysis · saved in the Library · started from the playbook X 1.0.0, changed here", in one paragraph.
2. Given the same on version 1, it ends at "1.0.0".
3. "X" is a link whose target is the Playbooks page; "1.0.0" is outside the link.
4. A saved analysis with no playbook reads "Analysis · saved in the Library · made by the Assistant, no playbook"; a draft keeps today's words.
5. The header gains no control, tag or line.

## Constraints

- One function decides the words; no second copy of them in a component.
- The note of a row in the Library (`LibraryTable.tsx`) and the report's subtitle keep their words.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, Library, playbook.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A link to one playbook, a notice of a removed or updated playbook (pending row 335).
- The name, renaming (epics 03 and 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that pin the earlier strings change in this ticket (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
