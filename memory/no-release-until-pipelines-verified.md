---
name: no-release-until-pipelines-verified
description: Never push a release tag until the release pipeline is verified end to end; v0.1.3 failed 2026-10-30 on a job that only runs on tags
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0da485a7-6618-45cf-bcaa-26caa95e071b
  modified: 2026-10-30T23:38:23.737Z
---

Do not cut a release (push a `v*` tag) until the pipelines are verified: CI green on the merge commit, every tag-only job of `release.yml` exercised since the last change that touched Compose or the workflows (rehearsal tag or equivalent), and the deploy order reviewed against what the server will do.

**Why:** on 2026-10-30 I tagged v0.1.3 right after PR #78 merged. The `images (runtimes)` job, which only runs on tags, failed because PR #72 had made `HIE_DB_PASSWORD` required in Compose without adding it to that job's dummy env. Nothing deployed, but Andy's rule is explicit: "no debes hacer release de nada hasta cerciorarnos de que los pipelines están bien".

**How to apply:** before proposing a tag, list the release workflow's jobs and when each last ran green; fix and rehearse first; a release is Andy's call after that report. See [[plan-before-acting]], [[release-data-seed-executed]], [[ci-cleanup-pending]].
