---
name: report-artifact-analyzed
description: "report-artifact executed 2026-12-08 — PR #546 open, CI green, 19/19 validated, slot 8; next /manual-validation; Andy's decisions; canvas publish and proposal delete still owed"
metadata:
  node_type: memory
  type: project
  originSessionId: d2b3a901-4e10-4017-859a-e704e2a90b75
  modified: 2026-12-08T22:36:27.495Z
---

`/analyze report-artifact` finished 2026-12-07: folder `.claude/workflow/features/report-artifact/`, worktree `.claude/worktrees/report-artifact` on `feat/report-artifact` (first commit 7b388ea1, not pushed: pending rows 288-291, brief marked planned), slot 8 (web 5974, titration 5962, assistant 3800, mcp 5960). 6 epics / 19 tickets (1 L, 12 M, 6 S). ROADMAP row already taken (#385, PR #537).

**Executed 2026-12-08:** PR #546 open (Closes #385), CI green, 19/19 tickets validated, stack down, slot 8 pristine; pending rows are 291-294. **Next:** `/manual-validation report-artifact` in a new session; merge is Andy's; then `/close-issue`.

**Manual validation run by me 2026-12-08:** epics 01-04 and 06 pass; 05 FAIL on S5 from an earlier version (panel stays on the earlier version after the answer; one request makes two versions, the `start` copy plus the write, and two Conversation lines). Next: `/execute report-artifact` for epic 05, then manual validation of 05 only. Local commit 7b3f0de1 (regenerated canvas.json after the merge of main) is not pushed. Told Andy, no answer yet: after Save to Library by the button the Assistant still believes the analysis is unsaved and asks (its context does not get the save); the Used-in list clips its fourth row. Slot 8 now has the Northgate sample loaded (it was empty) and `packages/ui/dist` was stale after the merge (rebuild before any browser check).

**Fix run 2026-12-08 (`/execute`):** commits 7b3f0de1, 1bcf0f97, d207753e, 5e26545d pushed to PR #546; the report writes of one turn (same X-Turn-Id) are now one version, like analyses, and the panel returns to the newest also when the turn is the Conversation's first to write the report. Six touched tickets revalidated, slot 8 pristine. Next: manual validation of epic 05 only. Seen and not touched (told Andy, issue candidates): idempotency key of start-from is global (reused on another report answers 404 report-not-found); header says "Being made" instead of "Updating" when another Conversation changes a report that has versions; two start-from calls in one turn record madeFrom of the intermediate one. Stale validation files: reused conversation ids and idempotency keys (runs leave data, conversations cannot be deleted by API), the sentence limit on the Assistant's answer (advisory), figure fingerprint must come from the report's `offers.blocks`.

**Manual validation of epic 05 redone by me 2026-12-08 (after the fix): PASS, all six epics manual=pass**, slot 8 pristine. PR #546 ready for Andy's review and merge; then `/close-issue report-artifact`. Seen in this walk and told Andy (not failures): the analysis row shows twice under the first answer when one turn makes, saves and reports; with a single version the Assistant's context said "version 1 open, not the newest" (it noticed and edited anyway); the failed-save line was not provoked by hand.

**CLOSED 2026-12-08 with /close-issue:** PR #546 merged by squash (00405292), stack purged, worktree removed (root-owned `apphost/hie/samples/northgate/processed` needed the throwaway-container removal again), slot 8 free, issue #385 closed, card Done, ROADMAP row Shipped. Local branch `feat/report-artifact` (5e26545d = PR head) deleted with -D after Andy said yes (`branch -d` refuses after a squash merge; ask each time). From a worktree session: ExitWorktree keep first, git -C to the root is refused before that.

Left for Andy to look at: report panel subtitle says "made by the Assistant" while the analysis panel adds ", no playbook"; a frame that never says ready never starts the host's 10 s deadline; `packages/ui/src/components/orb/orb-writing.tsx` comment still says board A19 (now A20); fidelity fails for Block, ChartFrame, CodeEditor, Figure independent of this branch (by diff reading) and CI does not run fidelity.

Pitfalls of this run: web tests' Vite servers emptied the dev server's `node_modules/.vite` (504 Outdated Optimize Dep, frames never drew) until the tests got their own cache dir (c368f4bc); validation files assumed an analysis is at version 1 after its first page write (it is 2: write version numbers as relative), used `other-organization` (dev has one Organization), and named fidelity for components without a fixture; a shared notes file in the scratchpad handed to every validator worked well.

Andy's decisions (the brief's table has all seven):
- What comes from the analysis stays on the version it was made from and says so; nothing moves or is made up underneath ("no mentimos ni maquillamos").
- A report has its own version, same behaviour as an analysis: every change bumps it by itself, Save adds none; dotted (1.0.0, 1.1.0), shown on the line under the header with the list (moved here from `report-publish-and-export`).
- "Used in N reports" is a dropdown beside the version control with each report as a hyperlink (proposal A); no History view; row 278 closed.
- A figure is the analysis's own piece of code shown isolated, never redrawn or a picture ("todo lo que construimos en un análisis es un bloque de código").
- Source = the report's text with references in view, read only. A linked number is a hyperlink to the analysis on the pinned version; Sources line at the end.

**Done 2026-12-09:** canvas "Titration · conversation first" republished as version 65 (91 boards) and the proposal canvas deleted, on Andy's rule [[canvas-publish-without-asking]]; docs PR #550 (branch `docs/canvas-v65-published`, worktree `.claude/worktrees/canvas-v65-published`) marks it published: merged 2026-12-09, worktree removed. The paragraph below is history.

**Owed by me (history):** after epic 01 folds the boards, ask Andy's go-ahead to publish to the public canvas "Titration · conversation first" ([[publish-to-canvas]]); then ask to delete the proposal canvas "Report · proposal 2026-12-07" (https://claude.ai/artifact/HgXBNNovivqAyCVbMJ6eaD; sources kept in the feature folder under `proposal/`).

How the folder was written (worked well): I wrote brief.md and a shared-contracts file, six sonnet writers wrote one epic each in parallel, then one consistency pass aligned contracts across epics. Writers diverge on cross-epic contracts (version of an empty report, error-code style, missing list/delete routes), so fix the contracts in the shared file before launching and always run the pass. My interpretation: next time decide route list, error-code style and the "created empty, first write is version 1" rule up front.

Related: [[analysis-page-craft-analyzed]], [[library-page-analyzed]], [[undrawn-ui-options-in-canvas]], [[git-identity-dev-worker3]].
