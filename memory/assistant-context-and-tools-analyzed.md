---
name: assistant-context-and-tools-analyzed
description: "assistant-context-and-tools (issues #38 #40 #43, slot 2) — executed 2026-11-09, 7/7 validated, PR #158 open with a green gate; next /manual-validation"
metadata:
  node_type: memory
  type: project
  originSessionId: f55e7ca8-3ae4-4a1c-86d7-7f56f7905c10
  modified: 2026-11-09T23:56:46.106Z
---

Analyzed 2026-11-09: issues #38 #40 #43, slot 2, 3 epics 7 tickets. Andy: the Assistant sees samples, never large data.

Executed 2026-11-09 with Andy's new flow (all tickets implemented first, in parallel tracks by workspace with a commit each; validators in parallel at the end). 7/7 committed and validated, gate green, PR #158 (https://github.com/HeliosSoftware/titration/pull/158). Stack down, slot 2 pristine. Next: `/manual-validation assistant-context-and-tools`.

Manually validated 2026-11-09 (3/3 epics pass, all by me with the driver, stack down pristine). PR #158 ready for Andy's review; after merge `/close-issue assistant-context-and-tools`. Epic 01 S3 needed another prompt (no TPAD template and no "Discharge" folder on the slot). Seen outside the feature: Home "Could not load the data line."; a New analysis Plan stopped at "0 of 5" once the Editor opened.

CLOSED 2026-11-09 with /close-issue: PR #158 merged, stack purged, worktree and branch removed, slot 2 free, issues #38 #40 #43 closed. Pitfalls of /close-issue from a session that lives in the worktree: `git -C <root>` is refused until `ExitWorktree keep`; `git branch -d` says "not fully merged" while local main is behind origin, so check the tip is an ancestor of origin/main and fast-forward local main (`merge --ff-only origin/main`), never `-D`.

Two tickets I closed on my own reading, worth a look in manual validation: 03/02 (the answer quoted the values but did not say "how they move"; the test block was 5 loose rows) and 03/01 (the 5-row LIMIT set through the Assistant was not kept in a fresh browser, so the block had 100 rows; the answer said "I read only the first 30"). Leftover: the ROADMAP "Shipped" line for #43 has no PR number.

Environment lessons from this run:
- A fresh slot has no FHIR sample: `node packages/fhir-load/src/cli.ts generate --out <dir>` then `load <dir> --url http://localhost:<hfs> --organization northgate-health`; without it blocks fail with "View encounters is not available". The seeded analyses give 0 or 100 rows and there is no TPAD template, so validation files must not assume a small result or that template.
- Assistant turns failing with "could not answer right now" = check `aspire logs assistant --apphost apphost/apphost.cs` for 401; the key lives in `.claude/workflow/secrets/secrets.json` (Andy gave a new one 2026-11-09, to be rotated, never pushed). Check it with a status-only call to api.anthropic.com/v1/models before launching validators.
- `up` stuck with only hfs=200 and ingest FailedToStart: python-runtime-setup refused the shared container because `~/.local/share/Titration/python-runtime/provisioning/runtime.json` named a containerId that no longer existed (two stacks provisioned at the same time). With Andy's approval I set containerId to the running container (backup `runtime.json.bak-20261109`) and `up` reused it. Ask before doing it again.
- Validators use the driver `<worktree>/.playwright-mcp/ui.mjs` (copy from features/frame-scroll/ui.mjs, node_modules symlink to packages/ui/node_modules; the MCP has no Chrome); each run is its own browser, so browser validators do run in parallel. Tell them not to stop at the first mismatch when later steps are independent.
- The validation said "Ran block N · ok" but main already reads "Ran block N · R rows": check main's wording before blaming the code.

Related: [[workflow-slots-and-cleanup]], [[playwright-driver-script]], [[execute-implement-then-validate]].
