# Ticket 01 · Titration keeps a fingerprint of each block of every version

Feature: `analysis-page-craft` · Epic: `07-new-mark` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `.agents/skills/backend/SKILL.md`, `docs/modules/02-analysis/analysis-versions/brief.md`, `docs/design/modules/02-analysis/brief.md` (A15-A18, Patterns)
- `services/titration/Titration.Application/Analyses/WritePage/AddedComponentFields.cs`, `Titration.Domain/Analyses/Pages/AddedComponent.cs`, migration `047_page_analysis_component_seen.sql`, `PageAnalysisAddedComponentsTests.cs`, `PageAnalysisSeenTests.cs`
- `services/mcp/Titration/PageAnalysisTools.cs` (`added`, `nothingAdded` on the writes), `services/assistant/.agent/skills/product/analysis-page/SKILL.md` ("Versions")
- `docs/decisions/0031-code-service.md` (Biome formats the page at the write door: the stored source is canonical)

## Requirement

What is new in a version is worked out by titration, never declared. A block is a direct child of `AnalysisPage`, or a direct child of a child that only groups (a `StatRow`, a `Fragment`, an element with no text of its own); markup of the page's own counts the same as a kit part. When a version is stored, titration computes for each block a fingerprint of its formatted source text and keeps, per version, the list of blocks whose fingerprint is not among the previous version's: each with its fingerprint, its line and its order on the page. Version 1 has none. The analysis read returns that list as `differs` for the version; the `added` list and its endpoints are replaced, and "Seen" is kept per person against the fingerprint.

The writes of the mcp service no longer take `added` or `nothingAdded`, and the skill loses those paragraphs: the Assistant only gives `change`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Writing a second version that adds a block of the page's own markup with no `id` and no `Part` lists exactly that block in `differs`.
2. Changing the text or the props of an existing block lists it; moving a block without changing it does not; removing a block lists nothing.
3. Re-running a calculation without writing the page creates no entry.
4. A playbook's analysis created by copy has no entry in its first version.
5. `titration_write_page` and `titration_edit_page` refuse an unknown argument `added` with the existing wording for unknown arguments, and the skill does not mention it.
6. Marking one as seen is kept for that person and survives a reload; another person still has it unseen.

## Constraints

- Deterministic: the same two sources always give the same list.
- Organization scope on every read and write.
- No migration of stored data: every deploy starts empty; replace the tables.
- The blocks are found with the same parser the write door already runs; no second JavaScript toolchain in the .NET service unless the report justifies it.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Drawing the mark (ticket 02).
- Marking removed blocks.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
