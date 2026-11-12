---
name: release-v017-deployed
description: v0.1.7 deployed to titration.heliossoftware.com 2026-11-05 without python-runtime (PR #108 made it optional); v0.1.6 Release exists but never deployed; fixture-clock test fix in PR #111
metadata:
  type: project
---

2026-11-05: v0.1.6 (57b4e41) published but its deploy was refused: the host had no `/opt/titration/python-runtime.env` (PR #90 made the runtime a hard requirement). PR #108 (Alvaro, merged a19c1d44) made python-runtime an optional Compose overlay chosen by the host's own files; without it titration runs `TransformRuntime__Executor: local` (embedded runner, as v0.1.5) and transformed loads stay off. v0.1.7-rc.1 green, v0.1.7 deployed on attempt 2 (run 42074155234): volumes wiped, TPAD 2026-10-22-v3 reseeded (3,045 patients, 1.51 M resources, 370 s), `titration 0.1.7 is running`, health ok. Andy's direction: the python-runtime work is considered over-engineered and will be reworked; keeping it optional avoids blocking releases.

**Why:** the hosted sandbox must be deployable without host-side provisioning; the runtime design is being reconsidered.

**How to apply:** a release still wipes and reseeds (FRESH_DEPLOY default true, no repo variable). Rehearsal tags (with a hyphen) never run the deploy job, so host-side preconditions are only caught by a real tag. Attempt 1 of v0.1.7 failed on the clock-dependent fixture in `python_runtime_test.py`, fixed in PR #111 (see [[tests-deterministic-platform]]); the v0.1.6 and the two rc tags/pre-releases can be deleted. Supersedes [[release-v016-deploy-refused]].
