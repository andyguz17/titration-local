---
name: release-v024-deployed
description: "v0.2.4 deployed 2026-12-09 (v0.2.3 published, never deployed); the deploy job is only exercised by a real tag, pitfalls of that day"
metadata:
  node_type: memory
  type: project
  originSessionId: 515e95ff-6634-4048-9ef0-db6e89db1651
  modified: 2026-12-09T20:25:12.186Z
---

v0.2.4 was tagged on `babd8e4c` and deployed green on 2026-12-09 (run 48384557602; seed by manifest 393 s, 24 of 24 resource types, 13690 patients, HFS 0.2.12, HIE 0.3.2). v0.2.3 is a published Release that never deployed. Andy chose 0.2.3 over my 0.3.0 suggestion: he keeps patch bumps even with several features.

- The `deploy` job runs only on a tag without `-`: no PR check and no rehearsal covers it. Before a release, diff the deploy job against the last tag that deployed and check what each new step needs on the Deploy runner (org-shared, neither Andy nor I have access). v0.2.3 stopped there on a missing `node`; PR #558 made the job install it with setup-node.
- A re-run of a failed deploy uses the workflow of the tagged commit, so a workflow fix needs a new tag.
- A rehearsal or release takes about an hour before the deploy (`verify / titration` 36-46 min); the deploy itself took 12 min.
- First rehearsal was red on a real publish race in playbook-studio (PR #557). A red rehearsal creates no Release: delete only the tag.
- A Release now has twelve assets (five images, the Compose bundle, a `.sha256` each); RELEASING.md still says ten and fourteen in places.
- The install smoke was not run (no Docker host named for it).

Related: [[no-release-until-pipelines-verified]], [[release-v020-deployed]], [[git-identity-dev-worker3]], [[pr-merge-is-andys]].
