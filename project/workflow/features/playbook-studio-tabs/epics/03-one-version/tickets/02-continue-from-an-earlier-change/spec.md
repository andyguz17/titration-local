# Ticket 02 · Continue from an earlier change

Feature: `playbook-studio-tabs` · Epic: `03-one-version` · Size: M · Depends on: `03-one-version/01-record-each-change`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- `.agents/skills/backend/SKILL.md`, `services/mcp/README.md`, `services/assistant/README.md`
- The same for an analysis: `services/titration/Titration.Application/Analyses/StartFromPageAnalysisVersion/`, `services/mcp/Titration/PageAnalysisVersionTools.cs` (`titration_start_from_analysis_version`) and how the turn says which version is open
- `services/mcp/Titration/PlaybookDraftTools.cs`, `services/assistant/src/conversation/infrastructure/playbook-draft-reader.ts`, `system-prompt.ts`, `services/assistant/.agent/skills/product/playbook-studio/SKILL.md`

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

A person looking at an earlier change of the draft asks for something, and the draft continues from there.

- `POST /playbook-drafts/{id}/changes/{changeId}/start` puts the draft back as it was in that change: its analyses in order, each at the content it had, its name, details and Guide. It is a new change at the top; nothing in the list is lost. Alone, its sentence is "Went back to: <sentence of that change>"; when the same turn goes on to write, it is one change with the sentence of what was written. Answers the draft; 404 `change_not_found` otherwise.
- An analysis removed since comes back; one added since leaves the playbook.
- The Assistant has the same as a tool, `titration_start_from_playbook_change`, and the context of the turn says which change is open in the studio, as it does for a version of an analysis. The tool to read the draft lists the changes with their ids.
- The skill of the studio says what a version is, that a draft's changes have no number, and what the tool is for.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After starting from a change the draft has the analyses and content of that change, and the list has one more.
2. Published versions are untouched.
3. The Assistant, asked for a change while an earlier one is open, builds on that one.

## Constraints

- What an analysis is restored to goes through its own versions: no second way to write a page.
- Tests check the tool call and the context, never the Assistant's words.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Continuing from an earlier published version: publishing it again stays the way back.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @titration/titration check` and `test` are green; `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/web check` are green when the contract moved. `pnpm --filter @titration/mcp test`, `pnpm --filter @titration/assistant check` and `test` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
