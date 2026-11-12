# Ticket 06 · Confirmed actions: save, restore, publish, deprecate

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Size: M · Depends on: `04-assistant-in-analysis/02-analysis-client-tools`, `02-mcp-tools/05-assistant-mcp-per-turn-and-apphost`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 5, 6, 7 and the risk note: the page re-reads after writes)
- `docs/modules/02-analysis/analysis-assistant/brief.md` (Scope: publishing and restoring; saving a version on explicit request)
- `AGENTS.md` (rules 1, 2, 9, 11, 13)
- `docs/modules/02-analysis/analysis-versions/brief.md` ("Behaviour": Save version with a message, History, Restore with confirmation, Publish with its checks, Deprecate and the banner), `docs/design/modules/02-analysis/brief.md` ("Action catalog": validate, publish, deprecate, restore propose; save a version is the person's, which decision 6 reads as "after an explicit request and the plan")
- `apps/web/src/pages/analyses/SaveVersionBox.tsx`, `HistorySegment.tsx`, `RestoreBox.tsx`, `AnalysisPublishPage.tsx`, `PublishChecklist.tsx`, `DeprecateBox.tsx`, `AnalysisHead.tsx` (the version number, the Published badge, the Deprecated banner), `src/stores/analyses.ts`
- `services/assistant/.agent/` (the orchestrator, `page-analysis-history`, `page-analysis-publish`, `tool-choice`), `services/mcp/README.md` (`titration_save_version`, `titration_list_versions`, `titration_get_version`, `titration_restore_version`, `titration_get_publish_checks`, `titration_publish_version`, `titration_deprecate_analysis`)
- `apps/web/src/shell/clientTools.ts` and the re-read rule of epic 03 ticket 03

## Requirement

Content in the `.agent` files plus the page checks, so the lifecycle actions happen from the Conversation the way they happen in the page.

- Save version: only when the person asks (never offered as part of another plan unless they asked to save). In the Editor, the plan names the message ("Save a version with the message Weekly rate") and `save_version` (client tool, so the code on screen is saved); outside the analysis pages, `titration_save_version`. The head then shows the number and no "Unsaved changes".
- Restore: `titration_list_versions` to find the number when the person names it loosely ("the previous one"), the plan names the exact number ("Restore version 0.1 as a new version"), `confirm_plan`, `titration_restore_version`; History shows the new version and the Editor the restored code.
- Publish: `titration_get_publish_checks` first; if any check fails, the Assistant lists the failing checks in plain words and does not plan a publish; if all pass, the plan ("Publish version 1.0 with the message <m>"), `confirm_plan`, `titration_publish_version`; the head shows the Published badge.
- Deprecate: the plan says it is read-only afterwards and that scheduled runs stop ("Deprecate <name>: it becomes read-only and its scheduled runs stop"), `confirm_plan`, `titration_deprecate_analysis`; the Deprecated banner appears.
- Explaining History: "What changed in the last version?" uses `titration_get_version` and answers from its facts and summary; no plan.
- The page re-reads after each write (epic 03 ticket 03); this ticket verifies it for these four actions and fixes the analyses store if a view does not refresh (History, the head badge, the banner).

## Acceptance

1. Given the Editor with unsaved changes and "Save a version with the message Weekly rate", when accepted, then the step `save_version` ran (client), the head shows the new number and no "Unsaved changes", the line reads "Saved version <n> · Weekly rate", and `GET /analyses/<id>/versions` lists it.
2. Given "Publish it" on an analysis whose checks pass, when accepted, then `titration_get_publish_checks` then `titration_publish_version` ran, the head shows the Published badge without a reload, and the line reads "Published 1.0".
3. Given "Publish it" on an analysis with a failing check, when it runs, then the answer names the failing check and no plan card appears; nothing changed.
4. Given "Restore the previous version", when accepted, then the plan names the exact number, `titration_restore_version` ran, History lists a new version at the top without a reload, and the line reads "Restored version <n> as <m>".
5. Given "Deprecate it", when accepted, then the plan sentence mentions read-only, `titration_deprecate_analysis` ran, the Deprecated banner shows without a reload, and the write client tools now refuse with "This analysis is read-only".
6. Given "What changed in the last version?", when it runs, then `titration_get_version` ran, the answer lists the changed blocks, and no plan card appeared.
7. Given a request "Add a block and save" , when the plan is shown, then it names both the block and the save in one sentence and one confirmation covers both.

## Constraints

- Approve a clinical draft is never offered nor done.
- Vocabulary: Save version, Publish, Restore, Deprecate, History, Published, Deprecated; never commit.
- No new tool; content in `.agent` and, if needed, the store's re-read targets.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Schedule changes (`analysis-schedule-and-activity`); compare runs; the Publish page's own UI.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test`, `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
