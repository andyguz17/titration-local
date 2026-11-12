# Ticket 02 · The Assistant knows how to delete an analysis

Feature: `analysis-delete` · Epic: `04-assistant` · Size: M · Depends on: `04-assistant/01-mcp-tools`, `03-by-hand/03-deleted-while-open`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-delete/brief.md` ("Decisions from the briefing" 1, 3, 7, 8)
- `AGENTS.md` (rules 1, 2, 9, 13)
- `.agents/skills/backend/SKILL.md` (the NestJS paragraph)
- `services/assistant/README.md` (Capabilities, Agents), `services/assistant/.agent/README.md` (the skills index and its rules; a skill file stays under 150 lines)
- `services/assistant/.agent/agents/assistant.md`, section "Versions and lifecycle" (the Deprecate recipe is the model)
- `services/assistant/.agent/skills/product/titration-overview/SKILL.md` (it says "An analysis is deprecated, never deleted." and lists "Saying an analysis is deleted" under Avoid: both are now false)
- `services/assistant/.agent/skills/product/tool-choice/SKILL.md` (the lifecycle tools and what needs a confirmed Plan)
- `services/assistant/.agent/skills/pages/page-analyses/SKILL.md` (the library row menu), `pages/page-analysis-publish/SKILL.md` (Deprecate)
- Tests: `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`, `knowledge-index.spec.ts`

## Requirement

The Assistant's instructions and knowledge files describe deleting an analysis as the product now does it. Instructions only: no behaviour is hard-coded in `services/assistant/src`.

- Recipe in `assistant.md`, next to Deprecate: asked to delete an analysis, call `titration_preview_delete_analysis`.
  - Can be deleted: state one Plan named "Delete <name>" whose text says what goes with it using the preview's numbers and that it cannot be undone; `confirm_plan`; on approval `titration_delete_analysis`; report "Deleted <name>". Nothing is deleted before the approval.
  - Published: say that a published analysis is deprecated first, and propose one Plan with two steps, "Deprecate <name>" then "Delete <name>", with what each step does; one confirmation; run `titration_deprecate_analysis`, then `titration_delete_analysis`. If the first step fails, stop and say so; do not delete.
  - A run is in progress: no Plan; say "A run is in progress. Try again when it finishes."
  - If a tool is refused after the Plan was approved, say the service's sentence as it is.
- `titration-overview`: an analysis can be deleted for good from the library row menu or by asking; a published one is deprecated first; deleting takes its versions, runs, schedule and documents with it; Deprecate remains the way to put a published analysis aside and keep it. Remove both false statements.
- `tool-choice`: the two tools in the lifecycle list; `titration_delete_analysis` among the tools that need a confirmed Plan; the preview is read-only and needs none.
- `page-analyses`: the row's ⋯ menu holds Move to… and Delete; Delete is disabled on a published analysis with "Deprecate it first."; the box opens under the row and says what is deleted.
- `page-analysis-publish`: where it describes Deprecate, one line that a deprecated analysis can then be deleted from the library.

## Acceptance

1. No knowledge file says that an analysis is never deleted or that saying "deleted" is to be avoided.
2. `assistant.md` names `titration_preview_delete_analysis` and `titration_delete_analysis` in a recipe that puts `confirm_plan` before the delete, and describes the two-step Plan for a published analysis.
3. In the web, with a draft open, "Delete this analysis." produces a Plan in the Conversation that names the analysis and says it cannot be undone; the analysis exists until the Plan is approved; after approving, the answer says it was deleted, the page shows the library, and the service answers 404 for the analysis.
4. With the published sample open, "Delete this analysis." produces an answer that says it is deprecated first and one Plan with a Deprecate step and a Delete step; rejecting it leaves the analysis Published.
5. The knowledge-file tests pass, every skill file is under 150 lines, and the skills index still matches the files.

## Constraints

- Vocabulary: Assistant, Conversation, Plan; "Delete" for this action, "Deprecate" for the other; never "chat", never "remove" for a deletion.
- One Plan, one confirmation (pending row 114); a Plan has a name and at most 8 steps.
- Copy the web shows is quoted exactly: "Deprecate it first.", "A run is in progress. Try again when it finishes.", "This cannot be undone."
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any tool, hook or code in `services/assistant/src` beyond test expectations that list tools or knowledge files.
- The owner rule (issue #169).

## Definition of done

- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No statement left stale in the files touched (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
