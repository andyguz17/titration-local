---
name: gate-red-environment-push-and-watch-ci
description: "When the local pre-push gate is red and it is probably the environment or the gate itself, push the PR anyway and monitor CI; CI decides (Andy, 2026-11-11)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 847b6949-98f2-419e-985b-99936e9ded1f
  modified: 2026-11-11T16:38:24.614Z
---

When the pre-push gate (`gate.js`, /execute step 4) fails and the failure is probably environmental and not a real bug of our changes, do not stop and ask: push, open the PR and monitor CI until it ends. CI is what really says whether the change is fine.

**Why:** Andy said on 2026-11-11 (analysis-row-windows, gate red on a `compose.python-runtime.yaml` step that exists neither in main nor in CI) that "this already happened several times" and stopping wastes his time. Related: [[local-delivery-workflow]] (CI is the gate), [[ci-minutes]].

**How to apply:** check quickly whether the red step touches the change (does main fail too, does CI run that step, is a local tool or file missing). If environmental: PR with a line in the body naming the locally red step, then watch the CI run; a CI red is real and goes back to an implementer. A red test, check or build of a touched area is still a real failure: stop and report. My interpretation: this covers /execute and any other pre-push run. The file-guard blocks edits to `<root>/.claude/workflow/gate.js` from a worktree session, so a stale gate step is for Andy to fix (`!`), not a reason to hold the PR.
