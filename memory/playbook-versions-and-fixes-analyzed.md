---
name: playbook-versions-and-fixes-analyzed
description: "playbook-versions-and-fixes — PR #559 open, CI green, 13/13 validated, manual 5/5 by me (2026-12-10); next Andy merges, then /close-issue, then a release; decisions and validation-recipe pitfalls"
metadata:
  node_type: memory
  type: project
  originSessionId: 31eb1733-211c-426b-8001-b53a7d920e27
  modified: 2026-12-10T00:34:03.236Z
---

Feature `playbook-versions-and-fixes` (2026-12-09/10), slot 6, worktree `.claude/worktrees/playbook-versions-and-fixes`, PR https://github.com/HeliosSoftware/titration/pull/559 (CI green, mergeable, 13/13 validated, manual validation 5/5 run by me, stack down and pristine, volumes kept). Canvas "Titration · conversation first" published as v67 from the branch. Next: Andy merges, `/close-issue playbook-versions-and-fixes`, then he wants a release.

Andy's decisions (2026-12-09, on a proposal canvas): everything in ONE pull request ("no quiero múltiples PRs"); after Publish the conversation stays the studio; a change makes the next version and the button reads Publish changes; one version selector under the header says what is installed, only one published at a time, going back = choose a version in the selector and publish it (he dropped a separate rollback board); Installed said once, never also in the header; new playbook = a drawn animated path in the TPAD style plus three steps with real examples ("ese tipo de placeholder vale oro"); attach by drop/paste "tan simple como ChatGPT o Claude desktop"; requirement answers kept until new data, no time limit. Bugs must be reproduced before fixing ("los bugs, primero deben reproducirse").

Left open with him: delete the proposal canvas "Playbooks and files · proposal 2026-12-09" (https://claude.ai/artifact/1UwVvruFD69efSBbKHaxRR; sources in the feature folder `proposal/`) — the delete tool needs his ask in the conversation; whether publish-checks should warn when a playbook reads no view; "People get version X" sits left (board CSS had it right); pending row 305 (earlier-version view undrawn).

**Validation-recipe pitfalls (cost a full validation round):** a draft whose calculations read no view (`select 1`) passes publish-checks but publish answers 422 `playbook_files_invalid` (rule requirements-invalid): test recipes must create a view (`POST /analyses/views`) and a calculation that reads it. `GET /analyses/{id}/calculation-results` without `?ids=` always answers empty. Titration tests that write pages need the code tools: run `python3 prepare_runtime_tests.py` in `services/titration` (or `pnpm --filter @titration/titration test`), otherwise "The code tools are not available". Service logs of a slot stack: `aspire logs titration` from the worktree's `apphost/`. `openapi.gen.ts` of the web is git-ignored: rebuild titration then `pnpm --filter @titration/web run generate` before web tickets that use new routes. Related: [[validation-file-pitfalls]], [[playbook-studio-analyzed]], [[canvas-publish-without-asking]].

CLOSED 2026-12-10 with /close-issue: PR #559 merged, shipped in v0.2.5 ([[release-v025-deployed]]), stack purged, worktree and local branch removed (worktree remove hit the root-owned HIE `processed` folders again), slot 6 free, no board card and no ROADMAP row. The proposal canvas still exists; Andy has not asked to delete it. Open questions left with him: publish-checks warning when a playbook reads no view, pending row 305.
