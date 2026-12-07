---
name: hfs-upgrade-analyzed
description: "hfs-upgrade CLOSED 2026-11-26: PR #453 merged (HFS 0.2.8 → 0.2.10), slot 3 free, no card; validation and close pitfalls"
metadata:
  node_type: memory
  type: project
  originSessionId: 04b85644-ada3-4ec6-9439-eeae9f8ec058
  modified: 2026-11-26T00:18:59.894Z
---

CLOSED 2026-11-26: PR #453 merged (merge commit a752ad49), worktree and volumes removed, slot 3 free, issue #244 closed, no board card and no ROADMAP row (a chore). Follow-ups elsewhere: hfs#2902, titration #450 (kept data profile redesign, unblocked by this).

What HFS 0.2.10 changed that Titration adapted to: distroless image (Compose health is probed by a separate `hfs-health` service; `hfs` itself shows no health state), `$sql-run` out of time answers 504 with code `timeout`, and with default limits the request limit wins the race and answers an empty 408 after 30 s (Titration reads both as "Timed out"). Compose limits are back to HFS's 30 s defaults; only rows-per-view stays at 2,000,000.

Pitfalls worth keeping:
- Manual validation of a Compose epic: own project `-p titration-hfs-upgrade`, WEB_PORT=5480; the seed takes ~15 min (885 s) and shows "0 of 24 objects" for minutes while HIE opens the submission, which is normal.
- No stack publishes views: to read views on Compose, generate `viewsBundleText()` from `packages/fhir-load/src/views.ts` and POST the transaction to HFS at its container IP with `X-Tenant-ID: northgate-health`.
- The feature folder and `git -C <root>` are refused from inside a worktree session: logs go to the scratchpad, and /close-issue needs ExitWorktree keep first.
- In a worktree session `dotnet` is not on PATH: prefix `PATH=/home/andres/.dotnet:$PATH DOTNET_ROOT=/home/andres/.dotnet`.
- `git branch -d` compares with the main checkout's HEAD; when local main is behind origin/main it refuses a branch that is merged. Check with `merge-base --is-ancestor <branch> origin/main` and leave the delete to Andy (never `-D`).

See [[hfs-pg-statement-timeout]], [[local-delivery-workflow]], [[workflow-slots-and-cleanup]].
