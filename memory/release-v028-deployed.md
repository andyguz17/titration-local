---
name: release-v028-deployed
description: "v0.2.8 deployed 2026-12-17 with PR #674 (demo polish #671); what is left open and how to measure the Assistant"
metadata:
  node_type: memory
  type: project
  originSessionId: 388dbadf-5192-4dda-b5a1-e578b89c896b
  modified: 2026-12-17T05:41:28.127Z
---

v0.2.8 deployed 2026-12-17 05:40 UTC, with no rehearsal by Andy's decision. The TPAD v9 load took 403 s and the whole deploy 11 min, not 3 h. v0.2.7 never shipped: Docker Hub refused the login of GitHub's runners.

**Open:** PR #683 (image pulls from mirror.gcr.io) is green and Andy merges it only if needed. Issue #671 stays open for the TPAD v9 comparison and for showing each option as it is ready (pending row 360); that one needs `eager_input_streaming` on the tool.

**Decided:** the Assistant stays on Sonnet 5.5 at medium effort; Opus 5.5 was as right, slower and 2 to 3 times the cost.

**How to apply:** measuring scripts are in `.claude/bench/` of the worktree `demo-polish-671` (`bench.py`, `variant.py`, `truth.py`), git-ignored. After moving knowledge into skills loaded on demand, check with a real model that they load: the tests did not see that `load_skill` was being guessed. Related: [[no-release-until-pipelines-verified]], [[probe-assistant-key-before-live-validators]].
