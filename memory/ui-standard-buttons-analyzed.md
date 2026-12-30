---
name: ui-standard-buttons-analyzed
description: "ui-standard-buttons closed 2026-12-15 (PR #614); decisions on sizes and round marks, and pitfalls for later UI validations"
metadata:
  node_type: memory
  type: project
  originSessionId: f043178c-aaba-4c1c-a8d5-4960112c7c9c
  modified: 2026-12-15T19:13:01.419Z
---

Closed 2026-12-15, PR #614.

Andy's decisions: button sizes are only what the boards draw (text 30/28/26, icon 32/28/24); the avatar stays round. Settled by me and told to Andy: round marks that are not controls (status dots, spinner, radio, orb) stay round, each counted in the guard test `standard-corners-and-shadows.test.ts`; the orb keeps its glow.

**Why:** later UI features reuse these rules, and the same validation traps will come back.

**How to apply:**
- A plain question ("How many patients are there by gender?") is answered in text; to get an analysis as test data ask "Create an analysis with a bar chart and a table of ...".
- Compare the running app with the board pictures before opening the PR: validators measured sizes and missed a wrong variant (New playbook filled instead of outlined) and header icons without a border.
- `pnpm --filter @helios/ui fidelity -- --all` takes 30+ minutes and already fails on main for Block, ChartFrame, CodeEditor, Figure, Proposal, SlashMenu.
- An implementer that leaves a background job cannot deliver a second report: tell it to leave none.
- Board cards may be drafts with no issue, titled `slug · text`: the /close-issue search for "(`slug`)" misses them. A draft's assignee is set with the GraphQL mutation `updateProjectV2DraftIssue`.
- `git branch -d` refuses when the local main is behind: `git branch -u origin/main <branch>` first.
- CI `frame` red at exactly 10 min is a slow image pull on the runner, not a test.
- A `cd` into the worktree moves the session's scope and file-guard then blocks writes to the feature folder; never go around it.

Related: [[web-serves-ui-dist]], [[board-vs-app-review-rule]], [[data-healthy-before-validators]].
