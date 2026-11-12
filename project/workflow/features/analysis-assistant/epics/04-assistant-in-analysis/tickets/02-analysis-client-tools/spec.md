# Ticket 02 · Analysis client tools

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Size: L · Depends on: `03-client-tools-and-confirmations/04-shell-describe-page-and-navigate`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 3, 5, 7)
- `docs/modules/02-analysis/analysis-assistant/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/shell/clientTools.ts` (`registerClientTool`, `registerPageDescriber`), `src/pages/analyses/AnalysisScaffold.tsx` (wraps every segment), `AnalysisPage.tsx`, `BlockList.tsx`, `BlockDetail.tsx`, `BlockOutputView.tsx`, `BlockFailureNotice.tsx`, `SaveVersionBox.tsx`, `RunsSegment.tsx`, `src/stores/analyses.ts` (`draftCode`, `setDraftCode`, `startRun`, `saveVersion`, the selected block, the one-second re-read of a running run), `src/services/analyses/index.ts`
- `docs/modules/02-analysis/analysis-runs/brief.md` ("Behaviour": stale, running, error, the source line), `analysis-versions/brief.md` (Save version over the code on screen)
- `services/assistant/.agent/skills/tool-choice/SKILL.md`, `page-analysis-editor/SKILL.md` (the names these tools were promised under)

## Requirement

Client tools registered by the analysis pages (every segment) while an analysis is open, plus the page describer. They do exactly what the person does in the page.

| Tool | Input | readOnly | What it does | `line` |
|---|---|---|---|---|
| `read_analysis` | `includeCode` (default false) | true | Returns `{ id, name, folder, status, latestVersion, segment, selectedBlockId, unsavedBlockIds, parameters, blocks: [{ id, position, type, title, inDocument, status, error?, clinicalDraft?, code? }], lastRun?: { id, at, status } }`; `code` is the code on screen (the unsaved draft when there is one) | "Read <name> · N blocks" |
| `select_block` | `blockId` or `position` | false | Opens the Editor segment if elsewhere and selects the block, scrolled into view | "Selected block N" |
| `set_block_code` | `blockId`, `code` | false | Writes the code into the Editor as an unsaved change (`setDraftCode`): the row, the detail and the head show "Unsaved changes" | "Wrote block N · unsaved" |
| `open_segment` | `segment` (editor, data, document, runs, history, publish) | false | Navigates to that segment of the open analysis | "Opened <name> · <Segment>" |
| `run_block` | `blockId` | false | The same as Run block: runs with the code on screen, waits until the run finished or failed (up to 120 s), returns `{ status, runId, result: { rows: N } \| { measures: [...] } \| { chart: true } \| { error } }` and `sources` `{ run, data: "de-identified", asOf }` when it finished | "Ran block N · ok" or "Ran block N · failed: <first line of the error>" |
| `run_analysis` | none | false | The same as Run in the head, same wait and result shape per block | "Ran <name> · ok" or "… · N blocks failed" |
| `save_version` | `message` | false | The same as Save version with that message: saves the code on screen, clears the unsaved marker, returns `{ number }` | "Saved version <number> · <message>" |

- The page describer returns the `read_analysis` result without code, so `describe_page` on an analysis page carries `state` with blocks, segment and unsaved ids.
- Waiting in `run_block` and `run_analysis` uses the store's existing re-read of running runs; after 120 s the tool returns `{ status: "running", runId }` and the line "Still running · block N".
- A deprecated or read-only analysis makes the write tools fail with "This analysis is read-only" before calling anything.
- Tools unregister when the analysis pages unmount.

## Acceptance

1. Given the Editor on `pending-by-weekday`, when the Assistant calls `read_analysis`, then the result lists every block with position, type, title and status, `segment` `editor`, and `unsavedBlockIds` empty; after a hand edit of block 1, it contains block 1's id and `read_analysis` with `includeCode` returns the edited code.
2. Given `set_block_code` on block 1 with `select 1 as n`, when it runs, then the row of block 1, the detail and the head show "Unsaved changes" and the Conversation line reads "Wrote block 1 · unsaved"; `GET /analyses/pending-by-weekday` on Titration still has the old code.
3. Given `run_block` on that block, when it runs, then the row goes Running then shows the result of `select 1 as n` (one row), the tool result has `status` finished and `sources.run`, and the line reads "Ran block 1 · ok".
4. Given `set_block_code` with `select * from no_such_view` and `run_block`, when it runs, then the row turns red with the error, the line reads "Ran block 1 · failed: …" and the result has `error`.
5. Given `save_version` with "From the Conversation", when it runs, then the head shows the new version number and no "Unsaved changes", the line reads "Saved version <number> · From the Conversation", and `GET /analyses/pending-by-weekday/versions` lists it.
6. Given the Data segment, when `select_block` with position 2 runs, then the browser is on the Editor with block 2 selected and scrolled into view.
7. Given a deprecated analysis open, when `set_block_code` runs, then it fails with "This analysis is read-only" and nothing changes.
8. Given `describe_page` on the Editor, when it runs, then `state.blocks` is present and `state.segment` is `editor`.

## Constraints

- No new service call: every tool uses the store's existing actions, exactly as the page's buttons do.
- Lines use the Editor's vocabulary: block N (position), Unsaved changes, Saved version.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Adding or deleting blocks from the page (the Assistant uses `titration_add_block` and `titration_delete_block`); approving a clinical draft; the skills that teach when to use these tools (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (each tool against the store with a mocked service; the describer; unregistration on unmount).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
