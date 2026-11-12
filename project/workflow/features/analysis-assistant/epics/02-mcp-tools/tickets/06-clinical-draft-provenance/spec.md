# Ticket 06 · Clinical draft provenance on add block

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Size: M · Depends on: `02-mcp-tools/02-titration-library-and-block-tools`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` ("Given, not asked": approving a clinical draft is never the Assistant's)
- `docs/modules/02-analysis/analysis-assistant/brief.md` (Scope: "Clinical text written by the Assistant lands as a clinical draft")
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 10 (who drafted it and from which document; Request changes and Approve)
- `services/titration/Titration.Application/Analyses/AddBlock/` (`clinicalDraft: null` today), `AnalysisDto.cs`, `ApproveClinicalDraft/`, `RequestClinicalDraftChanges/`, `Titration.Application/Home/IRecentAnalysesReader.cs`, `Titration.Infrastructure/Home/NpgsqlRecentAnalysesReader.cs` (the "Needs review" row), `Titration.Api/Analyses/AnalysesEndpoints.cs`, `Titration.Tests/Analyses/`
- `apps/web/src/pages/analyses/ClinicalDraftReview.tsx`, `BlockList.tsx`, `AnalysisHead.tsx` (the amber row, "1 clinical draft"), `apps/web/src/services/titration/openapi.gen.ts` (regenerated from the contract, ADR 0015)
- `services/mcp` `BlockTools` (ticket 02)

## Requirement

A commentary block the Assistant adds is a clinical draft that needs review, with its provenance.

Titration:
- `AddBlockCommand` and `POST /analyses/{id}/blocks` accept an optional `clinicalDraft: { draftedBy: string, from?: string }`. When present, the block is created as a clinical draft pending review with that provenance; the DTO exposes `clinicalDraft.draftedBy` and `clinicalDraft.from` alongside the existing fields. Absent, nothing changes.
- The Home "Needs review" rows include these drafts like any other pending draft.
- The OpenAPI document and `openapi.gen.ts` are regenerated.

MCP:
- `titration_add_block` sets `clinicalDraft: { draftedBy: "Assistant" }` whenever `type` is `commentary`, always; the tool description says so. Other types never set it.

Web:
- The clinical draft detail shows "Drafted by the Assistant" (from `draftedBy`) where it shows who drafted it; the amber row, the head count and Approve or Request changes behave as they do for any draft.

## Acceptance

1. Given `POST /analyses/pending-by-weekday/blocks` with `{ "type": "commentary", "code": "The rate rose in September.", "clinicalDraft": { "draftedBy": "Assistant" } }`, when it runs, then the new block has `clinicalDraft.status` pending (the existing field) and `clinicalDraft.draftedBy` `Assistant`.
2. Given that block, when Home is read (`GET` of the Home rows for the clinical reviewer role, as the existing tests do), then a "Needs review" row names the analysis.
3. Given the same request without `clinicalDraft`, when it runs, then the block is not a clinical draft (unchanged behaviour).
4. Given `tools/call titration_add_block` with type `commentary`, when it runs, then the block is a clinical draft with `draftedBy` `Assistant`; with type `sql`, it is not.
5. Given the Editor open on that analysis, when the person opens the draft block, then the row reads "Clinical draft · needs review" in amber, the head says "1 clinical draft", and the detail contains "Drafted by the Assistant"; Approve and Request changes are present for the reviewer role.
6. Given the MCP, when `tools/list` is read, then no tool approves a clinical draft.

## Constraints

- Approving stays a person's click; the MCP never exposes it.
- `draftedBy` is a display string stored with the block; no user table lookups.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Naming the reviewer or notifying them (pending row 118); documents as `from` sources (`analysis-assistant-part-2`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check`, `pnpm --filter @titration/titration test`, `pnpm --filter @titration/mcp check`, `pnpm --filter @titration/mcp test`, `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
