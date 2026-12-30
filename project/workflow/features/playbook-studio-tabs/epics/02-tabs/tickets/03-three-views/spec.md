# Ticket 03 · Analyses, Details, Source

Feature: `playbook-studio-tabs` · Epic: `02-tabs` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/conversation/PlaybookPanel.tsx`, `PlaybookAbout.tsx`, `PlaybookStoredVersion.tsx`, `PlaybookSource.tsx`; `apps/web/src/shell/useOpenPlaybook.ts` (the view in the address)
- Tests: `apps/web/src/shell/PlaybookStudioAbout.test.tsx`, `ConversationStudio.test.tsx`, `PlaybookStudioVersions.test.tsx`, `ConversationStudioSource.test.tsx`

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

The views of the studio read "Analyses", "Details", "Source", in that order, as one segmented control, and the address says which is open with those names.

- Try it is removed with everything written for it.
- Details shows what About shows today, with the same editing in place. The word "About" leaves the studio: labels, names for screen readers, notices and code of the studio. The About of the Playbooks page is another view and stays.
- Source stays as built.
- An address with a former view name opens Analyses. The view kept in the address survives a reload.
- The Assistant's instructions and tool descriptions that send a person to "About" or "Page" of the studio say the new names.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The control shows exactly Analyses, Details, Source.
2. Details lets the person edit the name, what it is for and the questions, and keeps them after a reload.
3. There is no "Try it", "Page" or "About" in the studio.

## Constraints

- Contracts keep the route `/about`; renaming it belongs to `playbook-auto-name-and-details`, which rebuilds it.
- Never tell the Assistant what no longer exists: write its texts as if it never had.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- New fields in Details, the Guide there, "Named by the Assistant" (`playbook-auto-name-and-details`).

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @helios/ui check`, `test`, `build` and `pnpm --filter @titration/web check`, `test` are green. `pnpm --filter @titration/assistant check` when its texts changed.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
