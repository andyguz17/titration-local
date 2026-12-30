# Ticket 05 · The line under the composer

Feature: `playbook-studio-tabs` · Epic: `02-tabs` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- `apps/web/src/pages/conversation/ConversationComposer.tsx` (`studioNoteOf`), `apps/web/src/pages/conversation/composer-placeholder.ts` and its test

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

While a playbook was never published the line under the composer reads exactly "You are changing a playbook. People get your changes when you publish. Nothing here is saved to your Library." A published playbook with changes keeps "You are changing a published playbook. People keep version 1.0.0 until you choose Publish changes." with its version. The placeholder stays "Say what the playbook should show or let people choose".

## Acceptance

Observable statements; the validator checks them from the outside.

1. The line of a draft reads as quoted.
2. The line of a published playbook with changes reads as quoted.
3. The placeholder reads as quoted.

## Constraints

- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- The line after publishing with nothing changed (`playbook-publish-asks`).

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @titration/web check` and `test` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
