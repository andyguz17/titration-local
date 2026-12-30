---
name: release-v029-deployed
description: v0.2.9 deployed 2026-12-22 14:16 UTC on 0a93226 (includes #769) after a first attempt blocked by the Actions budget
metadata:
  type: project
---

v0.2.9 deployed 2026-12-22 14:16 UTC from main `0a93226` (PR #769 frame-test fix included), HFS 0.2.14, HIE 0.4.0. The first tag (on 160c48f, 03:44 UTC) failed only because an Actions budget refused to start jobs; Andy raised the budget, the tag was deleted and recreated ([[failed-release-reuse-version]]). Every tag-only job (bundle with compose.postgres-tuned.yaml, the five images, deploy with the Gemini/Study env) ran green with no rehearsal. Run 51068730492, about 50 min.
