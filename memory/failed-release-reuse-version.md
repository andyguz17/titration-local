---
name: failed-release-reuse-version
description: "A release that never deployed keeps its number - delete the tag and re-tag on current main, no rerun and no new number"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 2b609cfa-4a00-465c-8489-7d897ac79119
  modified: 2026-12-22T13:24:53.410Z
---

When a release run fails before deploying (v0.2.9, 2026-12-22, Actions budget), Andy wants the same version again: delete the remote and local tag, re-tag current main (so later fixes like PR #769 are included), push. He rejected both "rerun failed jobs" (old commit) and bumping to a new number.

**Why:** the number never shipped, so reusing it keeps versions contiguous, and the rerun would miss fixes merged since.

**How to apply:** check first that no GitHub Release exists for the tag. Tag with `-c user.name/user.email` ([[git-identity-dev-worker3]]). Related: [[no-release-until-pipelines-verified]].
