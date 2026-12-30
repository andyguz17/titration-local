# Ticket 01 · Each change of a draft is kept

Feature: `playbook-studio-tabs` · Epic: `03-one-version` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- `.agents/skills/backend/SKILL.md`, `services/titration/README.md`
- `docs/decisions/` 0038 with its amendments
- `services/titration/Titration.Domain/Playbooks/Drafts/` (`PlaybookDraft.cs`, `PlaybookVersion.cs`, `DraftChanges.cs`), `services/titration/Titration.Application/Playbooks/Drafts/` (`DraftVersions.cs`, `ConversationDraftPieces.cs`, `PlaybookDraftDtos.cs`)
- `services/titration/Titration.Domain/Analyses/Pages/PageAnalysisWrite.cs` and `PageAnalysisVersion.cs`: how an analysis already makes one version per turn (`X-Turn-Id`)
- `services/titration/Titration.Api/Playbooks/PlaybookDraftsEndpoints.cs`; migrations in `services/titration/Titration.Infrastructure/Database/Migrations/`

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

Today a change to an analysis only marks the draft as changed. From this ticket the draft keeps its changes since the last publish.

- **One request, one change.** Everything written with one `X-Turn-Id` is one change, whichever analyses, name, details or Guide it touched. A write with no turn is a person's edit in Details: consecutive ones are one change.
- **A change holds** an id, what it did, when it was first written, and the draft as it was after it: its analyses in order with the version of each, name, details and Guide.
- **What it did**, one sentence: with one analysis changed, the last sentence the Assistant gave for it in that request; an analysis added, "Added <name>", also when its page is written in the same request; removed, "Removed <name>"; several analyses, "Changed <name> and <name>" or "Changed N analyses"; only the name, "Renamed to <name>"; only details or the Guide, "Edited the details" or "Edited the Guide". The first change of a playbook made from an analysis is "Started from <name>", also when its name, details or Guide are written in the same request. Working notes alone are not a change.
- **Publish** ends the list: the published version is what is kept and the draft has no changes until the next one.
- `GET /playbook-drafts/{id}/changes` answers `{"items": [{"id", "sentence", "madeAt"}]}`, newest first. `GET /playbook-drafts/{id}/changes/{changeId}` answers the draft as it was: `{"id", "sentence", "madeAt", "name", "purpose", "questions", "pieces": [{"id", "name", "version"}]}`; unknown ids are 404 `change_not_found`.
- The versions, `nextVersion`, `whatChanged` and `unpublishedChanges` of the draft stay as they are.
- ADR 0038 gains an amendment dated 2026-12-15: one number, and why the changes of a draft have none.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Two writes with one turn are one change; with two turns, two.
2. The list is newest first, each with its sentence and time.
3. A change read by id has the analyses and versions of that moment, not of now.
4. After Publish the list is empty; the next write starts it again.
5. Another Organization reads none of it.

## Constraints

- No backfill: stored data is wiped on deploy.
- Discarding the draft and deleting its Conversation delete its changes.
- Two writes of one turn at the same time give one change.
- Log ids and counts, never a sentence or a name.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- A limit on how many are kept; state in the report what one costs in storage.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @titration/titration check` and `test` are green; `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/web check` are green when the contract moved.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
