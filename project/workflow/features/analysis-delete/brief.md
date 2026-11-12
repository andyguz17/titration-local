# Delete an analysis from the library, by hand and through the Assistant

Slug: `analysis-delete` · Created: 2026-11-10 · Branch: `feat/analysis-delete` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-delete` · Slot: 2 · Issue: #167

## Request

"gh issue: Borrar analisis" — GitHub issue #167, "Analysis: an analysis cannot be deleted from the library, by hand or through the Assistant". By hand: Delete on the analysis in the library with a confirmation box in the pattern of Restore and Deprecate; afterwards it is gone from the library and from search. With the Assistant: "Delete this analysis." gives a plan, one confirmation in the Conversation, and it is gone; nothing is deleted before the person confirms. In both paths whatever used the analysis says so.

## Understanding

A person can delete an analysis from the library's row menu. The service decides who may delete what and says why not: a published analysis is deprecated first, a draft or a deprecated analysis can be deleted by anyone, and nothing is deleted while a run is in progress. The confirmation box opens under the row and says what goes with the analysis (versions, runs, documents). Deletion is for good. The Assistant does the same with a plan and one confirmation; for a published analysis it proposes a two-step plan, deprecate then delete.

## Scope

In:
- The Analysis design records the decision: brief v10, five new artboards, canvas v28.
- The service deletes an analysis and everything stored under it, including its documents and their files, and refuses with a stable code and a plain sentence when a rule forbids it.
- The library row menu has Delete; when it is not available it is shown disabled with the reason; the confirmation box opens under the row with the counts.
- The Assistant has a tool to read what a deletion would remove and a tool to delete; its instructions describe the plan.
- The manual testing matrix (4.8, 4.13), the ROADMAP and the READMEs tell the truth.

Out:
- Only the owner deletes a draft, and an administrator any draft: agreed, and put off until an identity provider and roles exist (today everyone is the same sample user). Issue #169, pending row 185 and a ROADMAP line carry it.
- Archiving instead of deleting (hidden but kept): after the MVP, recorded in the Decision log as the alternative not taken.
- The "Used by" list in the product, and "source deleted" in Report and CDS Hooks: drawn and decided now, built when Reports and "Measured by" exist (pending rows).
- Delete from inside an analysis: the library row menu is the only place.
- Deleting Conversations that were about the analysis: they stay; opening their origin shows "This analysis does not exist."
- Greying Delete while a run is in progress: the service refuses at confirmation instead (the library has no live run state).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which analyses can be deleted? | Draft and Deprecated. Published shows Delete disabled with "Deprecate it first." | Two deliberate steps before something in production disappears; Deprecate already stops scheduled runs. |
| 2 | What does deleting mean for the data? | Gone for good: the analysis, its blocks, results, versions, runs and schedule. | The database already cascades; no soft-delete pattern exists; Deprecate is the safety net. Archiving is post-MVP if ever needed. |
| 3 | A run is queued or running | The service refuses: "A run is in progress. Try again when it finishes." The box stays open; nothing is deleted. The menu item is not greyed for this. | The refusal is needed anyway (races, the Assistant); a greyed item would be a stale picture without live run state. |
| 4 | Whose work may be deleted? | Today anyone deletes a Draft or a Deprecated analysis. Agreed for later (issue #169): a Draft only by its owner ("Only <owner> can delete this draft.") and any draft by an administrator. | Deleting someone else's work in progress is the real risk, but the product has no identity yet: everyone is the same sample user, and the web names the person `maya` while the sample owner is "Maya Okafor". Andy, 2026-11-10: plan it, build it when identity exists. |
| 5 | Documents attached to the analysis | Deleted with it, record and file. | They are part of the analysis; no orphan files with hospital content. |
| 6 | What reports, hooks and tasks show | Rule decided now, built with each module: whatever points at a deleted analysis says so in place ("source deleted"), never breaks, never shows stale numbers. Pending rows for Report and CDS Hooks; Tasks already has "Reference gone". | Nothing outside Analysis refers to an analysis in code today. |
| 7 | Transparency before deleting | The box says the counts now ("3 versions, 12 runs and 2 documents are deleted with it. This cannot be undone."). A "Used by" list with a link to each report and hook is drawn and decided, built with Reports and Measured by. | The person must see what will happen; a list that is always empty today is not built. |
| 8 | The Assistant on a published analysis | It explains that it is deprecated first and proposes one plan with two visible steps, 1 Deprecate, 2 Delete, with one confirmation. Written in its instructions, not hard-coded; the service still refuses a direct delete of a published analysis. | Andy's call: the plan makes both steps visible. |
| 9 | Where the confirmation box opens | Under the row being deleted (proposal canvas, option B). The row's ⋯ is hidden while it is open; the folder's Rename and Ask stay. | It is evident what is deleted. |
| 10 | Where the action lives | The library row's ⋯ menu, under Move to…, in the danger tone. | The matrix (4.8) expects it there and the menu exists in the product. |

Technical decisions taken by the analyst (not product decisions):

- The service is the only place that knows the rules. Every analysis summary and the analysis itself carry `deleteBlocked`: `null` or `"published"` (a string so a later reason, such as the owner rule of issue #169, is one more value). The web and the Assistant only show it.
- `GET /analyses/{id}/delete-preview` (operation `PreviewDeleteAnalysis`) answers `{ title, owner, allowed, reason, versions, runs, documents }` with `reason` one of `null`, `"published"`, `"run_in_progress"`.
- `DELETE /analyses/{id}` (operation `DeleteAnalysis`) answers 204; 404 `analysis-not-found`; 409 `analysis_published` ("Deprecate it first.") and `analysis_run_in_progress` ("A run is in progress. Try again when it finishes.").
- Counts in the sentence: only the parts that are not zero, singular and plural correct; with nothing to count the sentence is only "This cannot be undone."
- If the analysis is already gone when the person confirms (404), the box closes and the row disappears.
- One log line at Information: who deleted which analysis of which Organization, with the counts. No titles, no PHI.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design` | Brief v10, artboards A35–A39, pending rows, artifacts registry | `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/design-brief/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/modules/02-analysis/brief.md`, `docs/design/mockups/analysis/build_analysis.py` |
| `services/titration` | Rules, preview query, delete command, endpoint, OpenAPI | `.agents/skills/backend/SKILL.md`, `Titration.Application/Analyses/DeprecateAnalysis/`, `Titration.Application/Analyses/DeleteBlock/`, `Titration.Application/Analyses/AnalysisGuard.cs`, `Titration.Api/Analyses/AnalysesEndpoints.cs`, `Titration.Infrastructure/Analyses/NpgsqlAnalysisWriter.cs`, `Titration.Infrastructure/Database/Migrations/` (004, 008, 012, 014) |
| `packages/ui` | A disabled menu item with its reason | `.agents/skills/ui/SKILL.md`, `packages/ui/src/components/confirm-box/`, the `DropdownMenu*` exports |
| `apps/web` | Row menu, box under the row, store, client, landing after deletion | `apps/web/src/pages/analyses/RowMenu.tsx`, `AnalysesTable.tsx`, `DeprecateBox.tsx`, `apps/web/src/stores/analyses.ts`, `apps/web/src/services/analyses/index.ts`, `apps/web/src/shell/permissions.ts` |
| `services/mcp` | Two tools | `services/mcp/Titration/LibraryTools.cs`, `VersionTools.cs`, `services/mcp/Titration.Mcp.Tests/TitrationToolTests.cs` |
| `services/assistant` | Instructions and knowledge files | `services/assistant/.agent/agents/assistant.md`, `.agent/skills/product/titration-overview/SKILL.md`, `.agent/skills/product/tool-choice/SKILL.md`, `.agent/skills/pages/page-analyses/SKILL.md` |
| `docs/testing`, `ROADMAP.md` | Steps 4.8 and 4.13, the feature's line | `docs/testing/MANUAL_TESTING_MATRIX.md`, `ROADMAP.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design` | The Analysis brief and canvas show the decision | 2 |
| `02-service` | One request deletes an analysis; every rule answers with its reason | 2 |
| `03-by-hand` | Delete from the library row menu with the box under the row | 3 |
| `04-assistant` | "Delete this analysis" is a plan, one confirmation, gone | 2 |
| `05-docs` | Matrix, ROADMAP and READMEs tell the truth | 1 |

## Design gaps recorded

Decided on the proposal canvas `https://claude.ai/artifact/Ep7A5T5EeDURxxfFyJ5Wno` (generator: `/home/andres/Helios/titration/.claude/workflow/features/analysis-delete/proposal.py`), folded in by epic 01 and deleted after it. Andy confirmed on 2026-11-10 the exact changes to the original canvas: the ⋯ column on the library artboards, new artboards for the menu and the box, and the status filter with three states (pending row 107). After the owner rule was put off the same day, the "draft of someone else" artboard (M3 of the proposal) is not folded in: five new artboards, A35–A39.

Rows added to `docs/design/05-pending.md` (first commit of the branch):

- 183: Report shows "source deleted" for a deleted analysis and feeds the "Used by" list; evaluate refusing to delete an analysis a report cites.
- 184: CDS Hooks "Measured by" shows a deleted analysis and feeds the "Used by" list.
- 185: Owner-only deletion of drafts and the administrator override, once identity and roles exist (issue #169); archiving left for after the MVP.

## Open questions

None. The briefing does not end with open questions.
