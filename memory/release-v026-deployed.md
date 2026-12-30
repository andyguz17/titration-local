---
name: release-v026-deployed
description: "v0.2.6 deployed 2026-12-10 on 4d968e22 (PR #564, playbook publish fix); tagged directly without a rehearsal by Andy's choice"
metadata:
  node_type: memory
  type: project
  originSessionId: cf7ade9a-4e17-48c9-b85b-b5fcb745aeef
  modified: 2026-12-10T16:49:02.370Z
---

v0.2.6 was tagged on `4d968e22` and deployed green on 2026-12-10 (run 48586150289; seed 519 s, 24 of 24, 13690 patients; `/health` answers 0.2.6; twelve assets, not a pre-release). It ships PR #564: derived playbook requirement paths the format accepts (publish no longer answers 422 `playbook_files_invalid` for views that read choices or extensions, such as `patients`) and the reason shown under "Could not publish" (pending row 306, undrawn).

- Andy chose "v0.2.6 directo" over a rehearsal: nothing under `.github`, `infra` or `apphost` had changed since the v0.2.5 deploy of the same day, and `verify` on the real tag stops a red release before anything is built. My reading: a direct tag is acceptable to him when the diff since the last green deploy is code only; still ask each time.
- The release run took some minutes to appear after the tag push (GitHub API answered 503 around then).
- The install smoke was not run (no Docker host named for it).

Related: [[release-v025-deployed]], [[no-release-until-pipelines-verified]].
