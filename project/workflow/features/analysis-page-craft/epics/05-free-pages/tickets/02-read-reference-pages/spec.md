# Ticket 02 · The Assistant can read the page of a playbook or of an analysis in the Library

Feature: `analysis-page-craft` · Epic: `05-free-pages` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `.agents/skills/backend/SKILL.md`, `services/mcp/README.md`
- `services/mcp/Titration/PlaybookTools.cs` (`titration_read_playbook`), `PageAnalysisTools.cs` (`titration_get_page_analysis`), `LibraryTools.cs`
- `services/titration/Titration.Application/Playbooks/PlaybookDtos.cs`, the Playbooks module and its README section; `docs/decisions/0038-playbooks-as-files-in-titration.md`
- `services/assistant/src/conversation/infrastructure/search-tools.ts`, `turn-toolbox.ts`, `installed-playbooks.ts` (what the turn context names)

## Requirement

Two reads give the Assistant references, as data:

- `titration_read_playbook_page` (playbook id, analysis name): the page source and the calculation names of an analysis of a native playbook of the catalog, whether the Organization installed it or not. Read-only; it copies nothing and records nothing.
- `titration_list_reference_pages`: the pages the Assistant may read as references for this Organization, most relevant first: the analyses in the Organization's Library, then the analyses of its installed playbooks, then those of the other native playbooks; each with its kind, id, title, one-line summary and length in lines. The source of a Library analysis is read with the existing `titration_get_page_analysis`.

Both are scoped to the Organization of the turn and found through `search_tools` like the other reads.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `titration_read_playbook_page` for `tests-pending-at-discharge` returns its page source for an Organization that has not installed it.
2. `titration_list_reference_pages` for an Organization with nothing lists the native playbooks' analyses; after an analysis is saved to the Library it comes first.
3. A playbook id that the catalog does not hold answers the existing not-found wording.
4. An analysis of another Organization is never listed or read.
5. The source is returned as text with a line count; a page above the tool's size limit is returned in ranges the caller asks for.

## Constraints

- MCP results are text.
- Titration owns the catalog; the mcp service calls titration, never reads playbook files itself.
- No values of the Organization's data are returned: source and titles only.
- The contract change is in `services/mcp/README.md` and titration's OpenAPI.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Guidance on when to read a reference (ticket 03).
- Rendering a reference to a picture.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
