---
name: release-v019-deploy-blocked
description: "v0.1.9 Release published 2026-11-10 but deploy failed: host cannot pull private GHCR image cds-hooks-server; check package visibility before any release that adds an external image"
metadata:
  node_type: memory
  type: project
  originSessionId: 1e0e99f5-e2e5-4242-a960-b9b2e3fd205b
  modified: 2026-11-10T21:22:17.036Z
---

2026-11-10: `v0.1.9-rc.1` (run 42898378192, green, 10 assets) and `v0.1.9` (run 42900369039) tagged on main 685c4019. The `v0.1.9` Release exists with 10 assets; the `deploy` job failed after the wipe and the seed (`seed: done · 3045 patients · 370s`) because the host got `unauthorized` pulling `ghcr.io/heliossoftware/cds-hooks-server:0.2.0`. That package is private (repo HeliosSoftware/cds); `hie` and `hfs` are public. Site answered 502 afterwards.

Fix is Andy's or an org admin's: make the package public, or `sudo docker login ghcr.io` on the host with a `read:packages` token that reaches it; then `gh run rerun 42900369039 --failed` (wipes and seeds again).

**Why:** the rehearsal/rc never deploys, so nothing before the real tag proves the host can pull a new external image.

**How to apply:** before a release whose `compose.yaml` adds or moves a `ghcr.io` image, run `gh api /orgs/HeliosSoftware/packages/container/<name> -q .visibility` and stop if it is private. Andy skipped the local gate and install smoke for this release ("vamos directo con remote"); the local gate was red only on timeouts under load. RELEASING.md still says twelve assets and a runtimes archive (now ten, no runtimes). See [[no-release-until-pipelines-verified]], [[release-v018-deployed]].

Update 2026-11-10 (later): Andy made the package public and re-ran; attempt 2 failed at `up --wait` with `titration-cds-1 is unhealthy`. Cause: the cds health check in `infra/compose/compose.yaml` had real newlines inside a single-quoted YAML scalar (folded into a malformed request). Site is up on 0.1.9 with every service ready, only the job is red. Fix: PR #182 (branch `fix/cds-healthcheck`, worktree `.claude/worktrees/fix-cds-healthcheck`). Next: Andy merges #182, then rc + release `v0.1.10` from the new main, then remove the worktree. Lesson: CI's `compose` job only runs `config`; no job starts the whole stack with `--wait`, so a broken health check of an external image reaches the deploy.

RESOLVED 2026-11-10: PR #182 merged (ed867c4b); `v0.1.10-rc.1` (run 42912099754) green, then `v0.1.10` (run 42913805031) green end to end: 10 assets, deploy green, `seed: done · 3045 patients · 370s`, site `/health` shows 0.1.10 with every service ready. Worktree and local branch removed. Left over: the `v0.1.9` Release and tag (bundle with the broken health check) and the rc tags, deleting them is Andy's call; RELEASING.md asset count still stale. Before a release that adds an external image, also run `docker compose -p <tmp> -f infra/compose/compose.yaml up -d --wait --no-deps <service>` locally.
