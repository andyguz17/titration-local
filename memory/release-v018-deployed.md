---
name: release-v018-deployed
description: "v0.1.8 released and deployed 2026-11-06 after a flaky-test chase (PR #140); rc tags left in place; suite flakes under CI load"
metadata:
  node_type: memory
  type: project
  originSessionId: e5a61314-ab5d-4b4c-8561-7e7aee4619bd
  modified: 2026-11-06T22:14:25.989Z
---

2026-11-06: v0.1.8 released from main ab88c4e0 (run 42299054667, 14 assets, deploy green, `seed: done · 3045 patients · 370s`, bundle shows 0.1.8). Content: HIE as data source (Home data line, Northgate binding, database and SQL Server sources removed), Analysis and Conversation UI polish, runner keepalive.

The first `v0.1.8` tag (67f1d0e4) failed `verify / titration` on a flaky test right after `v0.1.8-rc.1` passed on the same commit; the tag was deleted and recreated on the merged main. PR #140 fixed four flakes, each a different test in each CI run: run-worker seeding, code-editor tokens (#134), a real READ COMMITTED race in `PostgresSourceStartStore.Reserve`, and a `W1` substring in a ULID run id. The titration suite takes 6 to 11 minutes on the GitHub runner depending on load; a red `verify` on a tag is first compared against the previous green run of the same commit before blaming the content.

Tags `v0.1.8-rc.1` (pre-release with 14 assets), `v0.1.7-rc.1`, `v0.1.6-rc.1` remain; deleting them is Andy's call. Local branch `fix/run-worker-tests-seed-atomically` can go.

**How to apply:** release procedure as in [[release-v017-deployed]]; rc rehearsal then direct release worked; [[pr-merge-is-andys]] for the merge step; see [[tests-deterministic-platform]] for the "red gets fixed" rule.
