# Ticket 01 · A playbook keeps who named it and which Guide points are assumptions

Feature: `assistant-question-box` · Epic: `04-playbook-name-and-details` · Size: M · Depends on: none

## Read first

- `docs/modules/12-playbooks/playbook-auto-name-and-details/brief.md` ("Contracts and data"), read with `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md` decisions 5, 6, L10, L12, which override it
- `AGENTS.md` (rules 1, 2, 3, 9, 13, 15, 20, 21)
- `.agents/skills/backend/SKILL.md`
- The precedent for "who gave the name": `services/titration/Titration.Infrastructure/Database/Migrations/050_page_analysis_title_set_by.sql`, `Titration.Domain/Analyses/Pages/TitleSetBy.cs`, `Titration.Application/Analyses/Pages/TitleNaming.cs`, `services/mcp/Titration/PageAnalysisNameTools.cs` (answer `done: false`, reason `title_set_by_person`)
- `services/titration/Titration.Domain/Playbooks/Drafts/PlaybookGuide.cs` (`GuideEntry`), `Titration.Application/Playbooks/Drafts/` (`UpdatePlaybookDraftAbout`, `RenderPlaybookGuide`), the snapshots in `playbook_versions` and `playbook_draft_changes`
- `services/mcp/Titration/PlaybookDraftTools.cs` (`titration_write_playbook_about` and the Guide tools)
- `services/assistant/src/conversation/infrastructure/system-prompt.ts` (217-263) and `playbook-draft-reader.ts`

## Requirement

Record who gave a playbook its name, and which points of its Guide are assumptions of the Assistant.

- A playbook draft keeps whether its name was set by the Assistant or by a person, the same way an analysis keeps `title_set_by`. A name written through the Assistant's tool is the Assistant's; a name sent by the person from the web is the person's. A draft started from an analysis (Save as playbook) takes the mark of that analysis's title.
- The Assistant's tool that writes the name does not change a name a person gave: it answers that nothing was done, with a stable reason, and still writes the other fields sent in the same call.
- A point of the Guide can be stored as an assumption of the Assistant. The tool that writes the Guide can set and clear it per point. A point is never stored as a rule the person gave unless a person's answer made it so (epic 05 does that).
- Both facts are in the draft the web and the tools read, in every snapshot of the draft (versions and changes), and in a published version. The rendered `guide.md` says which points are assumed.
- When the Assistant's turn context describes the open playbook, it says who named it and how many Guide points are assumptions; reading the Guide through the tool returns the flag per point.

## Acceptance

1. Given a new draft, when the Assistant's tool writes a name, then the draft reads back with the name marked as the Assistant's.
2. Given a draft, when the person renames it from the web, then the draft reads back with the name marked as the person's.
3. Given a name marked as the person's, when the Assistant's tool sends another name together with a purpose, then the name is unchanged, the answer says the name was not changed with its reason, and the purpose is written.
4. Given a draft started from an analysis whose title a person gave, then its name is marked as the person's; from an analysis the Assistant named, as the Assistant's.
5. Given a Guide point written as an assumption, then the draft, its next version snapshot and the Guide file in Source all say that point is assumed; cleared, none of them does.
6. Given a published version, then it carries the same marks its draft had when published.

## Constraints

- One place for the rule "a person's name is not overwritten": the application layer, as `TitleNaming` does for analyses; the MCP tool only reports it.
- No migration or backfill of stored playbooks: everything stored is wiped on deploy. New columns and jsonb fields with defaults only.
- Every consumer of the changed DTOs and tool answers changes in this ticket (web types, MCP, Assistant reader, tests); no compatibility path (AGENTS.md rule 20).
- The Guide's open expert questions and the `Changed` mark are not touched here.
- Vocabulary: Assistant, playbook, Guide, Organization. Structured logs with ids, no content of the Guide in logs.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change to what Details or the header shows (ticket 03) and to the Assistant's instructions (ticket 02).
- Publish gates and turning an assumption into a rule (epic 05).
- Limits of name, purpose and questions: unchanged.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/mcp test`, `pnpm --filter @titration/assistant check` and `test`, `pnpm --filter @titration/web check` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
