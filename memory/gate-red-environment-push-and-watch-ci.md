---
name: gate-red-environment-push-and-watch-ci
description: "No local pre-push gate in /execute: once everything is validated, push the branch, open the PR and monitor CI; CI reds are real, never the environment (Andy, 2026-11-22; supersedes the 2026-11-11 version)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d2bdd5de-c201-4833-8c51-2a2e18b16bd4
  modified: 2026-11-22T15:52:48.545Z
---

Rule from Andy, 2026-11-22 (after shell-frame, where the local gate first failed on a stale Node path): the pre-push gate does not need to run locally; it only delays things. Once every ticket is validated, the branch is pushed, the PR opened and CI monitored until it ends.

**Why:** his words: the local run "solamente atrasa las cosas" and pushing straight to CI means "las fallas no son atribuidas al ambiente". Earlier step of the same idea on 2026-11-11: a local gate red by environment was already "push anyway and watch CI".

**How to apply:** `/execute` step 4 (skill, committer agent and workflow README rewritten 2026-11-22): stack down, committer pushes and opens the PR with no gate, I watch `gh pr checks <n> --watch`; a CI red goes back to an implementer with the job's error line, then push and watch again. `gate.js` stays only as a tool Andy may run by hand. My interpretation: this also covers any other push I prepare (fix branches, docs PRs), not only /execute. Related: [[local-delivery-workflow]], [[ci-minutes]], [[pr-merge-is-andys]].
