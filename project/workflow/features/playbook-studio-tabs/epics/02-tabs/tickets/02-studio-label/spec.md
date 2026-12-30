# Ticket 02 · The label in the top bar

Feature: `playbook-studio-tabs` · Epic: `02-tabs` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- `.agents/skills/ui/SKILL.md`
- Board P5: the black label beside the name
- `packages/ui/src/components/topbar/topbar.tsx`, `apps/web/src/shell/AppTopbar.tsx`, `apps/web/src/shell/Shell.tsx`, `apps/web/src/shell/useConversationStudio.ts`
- `docs/modules/03-report/report-studio-page/brief.md` (it needs the same label with other words; if `main` already has it, use it)

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

In a Conversation that is making a playbook the top bar shows the name of the playbook followed by the label "Playbook studio". The library's top bar takes the label as text, so the report studio can use it with its own words. Closing the panel keeps the label, because the Conversation is still the studio; discarding the playbook takes it away and the title of the Conversation is back.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The top bar of a studio shows the playbook's name and "Playbook studio".
2. Any other Conversation shows its title and no label.
3. After discarding the playbook the label is gone without a reload.

## Constraints

- The label is text for a screen reader too.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Renaming from the top bar.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @helios/ui check`, `test`, `build` and `pnpm --filter @titration/web check`, `test` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
