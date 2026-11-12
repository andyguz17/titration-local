---
name: report-workbook-analyzed
description: "report-workbook analyzed 2026-11-11 (slot 4, 6 epics 14 tickets, Report canvas v16); first feature written for the two-phase /execute; decisions and pitfalls"
metadata:
  node_type: memory
  type: project
  originSessionId: 8afaf738-7540-458a-ac26-a4ab81ccdc4e
  modified: 2026-11-11T20:38:49.691Z
---

`/analyze report-workbook` done 2026-11-11. Branch `feat/report-workbook`, worktree `.claude/worktrees/report-workbook`, slot 4 (web 5574, titration 5562, assistant 3400, hfs 5570). 6 epics, 14 tickets (5 L, 8 M, 1 S). Branch commits: design fold `6e9a0ab3` (Report canvas v16, Report brief v3 with a Decision log, pending rows 189-191), then `docs(report): mark report-workbook planned`. Next: `/execute report-workbook`.

Same session changed the workflow (Andy's request): `/execute` is two-phase. Phase A implements and commits every ticket; phase B starts the stack once and runs one validator per ticket in parallel; FAIL goes back to an implementer as a fix. `state.js` has status `implemented` and `next` answers `VALIDATE <ids>`. Only smoke-tested with `next`; the first real run is this feature. Backups of the old files were in the session scratchpad (gone with the session). Supersedes the ordering described in [[execute-implement-then-validate]].

Andy's decisions:
- Nothing seeded, see [[no-titration-seed-data]]: no sample report, no seeded run; validations run TPAD for real and create their own report.
- What needs identity, roles or a later feature is drawn in place, disabled, with "Later" ("Later release" in a choice list). No approver, no viewer scenario.
- `=` and Insert pick from the From the run list (option A of three drawn on a proposal canvas); the in-place list was "complicada, el usuario se puede perder".

My own calls, told to Andy only in the hand-over (reopen if he objects): section Markdown is the single stored form and bindings are parsed from it on save (no place/remove endpoints); numbers are only scalars of summary outputs, not table cells; two section states (empty, written); ticket 06/02 removes Home's hard-coded Q3 briefing rows.

Executed 2026-11-11: 14/14 implemented and validated (two validation rounds, 3 fix commits), gate green on the second run, PR #199 (https://github.com/HeliosSoftware/titration/pull/199), stack down, slot 4 pristine. Next: `/manual-validation report-workbook`, then Andy merges and `/close-issue`. To look at in manual validation: only the title of a library row is a link; a placed table is 945 px in a 688 px box that scrolls inside itself; the Link button of the writer is disabled; `waitingFor` says "1 sections empty"; the Sources appendix in the Editor updates only after a reload; Source has only the Insert group in its toolbar; no "2 more numbers" cap.

Execution pitfalls (two-phase /execute, first real run):
- A fresh slot's HFS is empty: load the FHIR sample (see [[assistant-context-and-tools-analyzed]]) right after `stack.py up`, before any validator, or runs fail with "View … is not available".
- The Playwright MCP has no Chrome: set up `<worktree>/.playwright-mcp/ui.mjs` + README + node_modules symlink before phase B and launch all browser validators in parallel (each run is its own browser). This run's driver gained `type`, `key`, `dark`, `console` steps.
- The feature folder is not writable from the worktree session: stale validation steps are corrected in the validator's prompt.
- Stale-step patterns to avoid when writing validation files: `grep -c "error"` on a check whose command line contains `-warnaserror`; grepping a symbol name in an index that uses `export *`; "no console error" after a step that provokes a 422 on purpose; "search the page" when a disabled Later control carries the word; POST /analyses needs `serviceLine`; "my report is on Home" while other validators create reports (Home shows 4).
- jsdom does not catch focus/contentEditable faults: the writer lost typed keys only in real Chromium. Have implementers of writing surfaces try the driver.
- Parallel tracks by workspace worked (backend chain, packages/ui, apps/web); committers must stage explicit paths while two implementers share a workspace or the port shift is applied.
- Web vitest files time out under load (NewReport, PlaceFromTheRun, TransformsNavigation, analyses BlockCode); they pass alone. Run the gate on a quiet machine.

Pitfalls:
- A canvas publish is refused until a whole-artifact `read` (not just `project/canvas.json`) and a `scope: files` listing were done in the session.
- `build_report.py` needs `<root>/project/canvas.json` to exist before it runs (copy the repo one in).
- Regenerating Report redrew every board's sidebar (shell moved on since v15) and I updated the canvas `ds/titration` copy to the v7 bundle; not visually checked.
- A proposal canvas has no orb upload: strip the `brand__logo` img.
- Validation commands that call dotnet carry the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix ([[worktree-session-env-prefix]]).

Manual validation complete 2026-11-11: 6/6 epics pass. Epic 02 failed S1 first (empty library had no filter/search), fixed in c09bdf6d, redone by me with the driver (S1 through the `route` step from /analyses, since slot 4 holds 53 reports). Open point told to Andy: a library row opens only from its title link, clicking elsewhere on the row does nothing. Next: Andy merges PR #199, then `/close-issue report-workbook`.

CLOSED 2026-11-12: PR #199 merged (after a merge of main, conflicts only in ROADMAP.md and docs/design/03-artifacts.md), worktree, branch and the four volumes removed, slot 4 free. Leftovers: ROADMAP.md still lists the report workbook under Now as "Branch feat/report-workbook" (should move to Shipped with #199 in the next PR); proposal canvas "Report · proposal 2026-11-11 · picking from the run" is Andy's to delete; placing a table from the run was not re-checked in the browser after main brought row windows (#192).
