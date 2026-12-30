---
name: release-v0210-deployed
description: "v0.2.10 deployed 2026-12-23 06:02 UTC on d48e005 (includes #786 connector) after a rehearsal with one webkit flake"
metadata:
  node_type: memory
  type: project
  originSessionId: dcf7e293-9df9-48bb-b5a8-426e42d04498
  modified: 2026-12-23T06:02:36.915Z
---

v0.2.10 deployed 2026-12-23 06:02 UTC from main `d48e005` (PR #786 external agents connector, #789 preview eye travel). Run 51251924875, about 63 min, every job green first try.

Rehearsal tag `v0.0.0-rehearsal.202612230247` (run 51231374200) failed once on `verify / frame`: webkit only, `apps/web/frame-test/part-fold.spec.ts:288` "keep their tag where it is when the Assistant then corrects a part inside them, in the page" (expected 36, received 4). A failed-jobs rerun passed, so it is intermittent; watch it in later runs. Rehearsal tags publish a GitHub pre-release and skip deploy. Related: [[no-release-until-pipelines-verified]], [[release-v029-deployed]].
