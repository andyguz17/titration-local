# Ticket 03 · The version line and its list

Feature: `playbook-studio-tabs` · Epic: `03-one-version` · Size: M · Depends on: `03-one-version/02-continue-from-an-earlier-change`, `02-tabs/04-tabs-and-panel`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- `.agents/skills/ui/SKILL.md`
- Boards P5, `Studio-Draft-Changes`, P25 to P27
- `apps/web/src/pages/conversation/PlaybookVersionLine.tsx`, `apps/web/src/pages/conversation/ArtifactVersionLine.tsx`, `apps/web/src/pages/conversation/PlaybookStoredVersion.tsx`, `apps/web/src/pages/conversation/PlaybookPublish.tsx`, `apps/web/src/pages/conversation/PlaybookPieces.tsx` (`PreviewLine`)
- `packages/ui/src/components/version-list/`; `apps/web/src/stores/playbook-versions.ts`; `apps/web/src/shell/useOpenPlaybook.ts`
- Test: `apps/web/src/shell/PlaybookStudioVersions.test.tsx`

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

One line under the header, for every playbook in the studio, in this order: the version control, what the last change did, when, and "Preview with <Organization> data".

- The control reads "Version 1.0.0 · draft" while it was never published, "Version 1.0.0" when what is shown is what people get, "Version 1.1.0 · draft" when it was changed since. The tag "Not published" goes; "People get version 1.0.0" and "Installed" stay as built for a published playbook.
- It opens a list: the draft with its changes under it, newest first, each with what it did and when and no number; then the published versions as today.
- Picking a change shows the playbook as it was: its tabs, Details read-only, no +, no Publish, no bin; "Back to the draft" in the line; the address keeps the change, so a reload shows it. Asking for something from there continues from it, and the studio shows the draft again.
- Picking a published version works as built ("Back to version X", "Publish this version").
- The list and the line follow a new change without a reload.
- A playbook with no analysis and no change shows no line. While the changes are being read, or could not be, the list says it as the one of versions does today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A draft reads "Version 1.0.0 · draft", what the last change did, and when.
2. The list shows the changes with no number and the published versions under them.
3. An earlier change is read-only, with "Back to the draft" and no Publish.
4. After Publish the control reads "Version 1.0.0"; after another change, "Version 1.1.0 · draft".
5. Switching tabs does not change the line.

## Constraints

- Extend the version line of the library; do not write a second one. Analyses and reports keep theirs as it is.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- The line after Publish as `playbook-publish-asks` draws it.
- The mark of what changed on the page (`analysis-new-mark`).

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @helios/ui check`, `test`, `build` and `pnpm --filter @titration/web check`, `test` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
