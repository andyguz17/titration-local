# Ticket 01 · The playbook starts from a copy

Feature: `playbook-studio-tabs` · Epic: `04-nothing-for-the-library` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- `.agents/skills/backend/SKILL.md`, `services/titration/README.md`, ADR 0038
- `services/titration/Titration.Application/Playbooks/Drafts/StartPlaybookDraft/StartPlaybookDraftHandler.cs`, `services/titration/Titration.Application/Playbooks/Drafts/ConversationDraftPieces.cs`, `services/titration/Titration.Application/Playbooks/Drafts/AddPlaybookPiece/`, `services/titration/Titration.Application/Playbooks/Drafts/DiscardPlaybookDraft/`
- `services/titration/Titration.Domain/Analyses/Pages/`; the calculations and kept results of an analysis
- The web after Save as playbook: `apps/web/src/stores/playbook-draft.ts`; the tools that start a draft or add an analysis: `services/mcp/Titration/PlaybookDraftTools.cs`

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

Today the first analysis of a playbook is the person's own analysis, so a change asked for in the studio changes what they saved.

- Save as playbook, and the Assistant starting a playbook from an analysis, make a copy: a new analysis with the same name, page, calculations and results, at its first version, with no mark of the Library. The playbook holds the copy. Adding an existing analysis of the Conversation to a playbook copies it too.
- The original stays as it was and where it was: in its Conversation, in the Library if saved, with its versions and reports.
- The studio opens on the copy with its figures, with nothing to run again by hand.
- An analysis made while the Conversation is the studio belongs to the playbook as today, once.
- Discarding a playbook takes its copies with it; analyses made in the studio stay in the Conversation, as built.
- Asked to change "the analysis" in the studio, the Assistant works on the one in the playbook: the context of the turn names the analyses of the playbook by id.
- ADR 0038 says it in an amendment dated 2026-12-15.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The analysis in the playbook has another id than the original, and the same page and figures.
2. A change in the studio leaves the original's page and version as they were.
3. The playbook can be published without running anything again.
4. Discarding leaves the original and no copy.

## Constraints

- Starting a playbook is all or nothing: no copy is left behind when it fails.
- A try again of the same turn does not make a second copy.
- The refusal `analysis_from_playbook` stays.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- A copy of a whole playbook (`playbook-copy-native`).

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @titration/titration check` and `test` are green; `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/web check` are green when the contract moved. `pnpm --filter @titration/mcp test` is green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
