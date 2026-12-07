---
name: release-v0111-deployed
description: "v0.1.11 released and deployed 2026-11-13 (PR #242 generic views + TPAD v5 with four HFS limits at 300 s); hosted seed 543 s, 34 of 34 views; follow-ups open"
metadata:
  node_type: memory
  type: project
  originSessionId: 0c95130d-2244-4e38-a838-8a541fe869ac
  modified: 2026-11-13T17:59:52.346Z
---

v0.1.11 was tagged on `fcb688b7` (merge of PR #242) and deployed green on 2026-11-13, tagged directly without an rc (Andy's choice under a one-hour deadline; `release.yml` had not changed since v0.1.10 and the PR's CI had built the four images). Run 43473333535: verify, images, bundle, Release (10 assets), deploy 12 minutes. Hosted seed: `seed: done · 3475 patients · 543s`, 24 of 24 against the manifest, 34 of 34 views answer; `/health` says 0.1.11 with every service ready.

**Why it matters later:** the hosted host loads TPAD v5 in about 9 minutes now, not the 40 the docs and the release skill still say (they also still say 3045 patients and twelve assets in places).

**How to apply:**
- Open after this release: HeliosSoftware/hfs#2577 (statement timeout vs SQL query timeout, 500 instead of a timeout), titration #244 (bring the four limits back down, rethink row counts in the view list).
- Not fixed: `GET /analyses/views/profile` asks HFS for the 34 views at once (67 s on dev-worker3) and the MCP gives titration 30 s, so `titration_get_data_profile` probably fails on the hosted stack with the Assistant on; no issue opened yet, Andy was told twice.
- The feature's `state.json` lives on the other machine and still has epic 01 as failed; the worktree `.claude/worktrees/generic-views-tpad-v5` on dev-worker3 waits for /close-issue.

Related: [[hfs-pg-statement-timeout]], [[no-release-until-pipelines-verified]], [[release-v019-deploy-blocked]].

**Update, same day:** the data profile gap was fixed and released as **v0.1.12** (PR #246, issue #245, run 43485829239, tagged direct on `dec0f94c`). `DataProfileKeeper` keeps the profile per Organization in memory (worked out at start, 4 views at a time, current 15 min, stale answered while a new one is worked out). Hosted: seed 564 s, profile worked out about 2 minutes after titration started (34 views, 0 problems), then answered in 0.12-0.16 s through the public URL. Left for later, noted on #245: refresh on new data instead of by the clock, persist if instances multiply; the other tools that read a large view still wait on HFS (hfs#2574, release expected the week of 2026-11-16); the Assistant's MCP client uses the library's 60 s default and the turn's stream sends no heartbeat. `LimitedAnalysisComputeTests.An_observer_that_blocks_before_returning_stops_the_run_as_an_output_failure` failed once in CI and passed on rerun (flaky, see #189). Worktrees `generic-views-tpad-v5` and `data-profile-kept` on dev-worker3 wait for cleanup.
