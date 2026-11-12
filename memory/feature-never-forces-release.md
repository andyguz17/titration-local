---
name: feature-never-forces-release
description: "A feature never includes or forces a release; releases are always out of a feature's scope"
metadata:
  node_type: memory
  type: feedback
  originSessionId: df136abc-cf28-4168-8e65-3e9c4034b52b
  modified: 2026-11-11T14:43:42.077Z
---

Andy, 2026-11-11, during /analyze of issues #98 + #82 (issue #98 ended with "…and release"): "Un feature nunca tendrá u obligará a un nuevo release, queda afuera."

**Why:** a release is his own separate step; a feature ends at its pull request.

**How to apply:** in /analyze never ask whether the release is in scope and never write a release ticket or epic, even when the issue text asks for one; list "release" under out of scope. The feature's validation may still prove what a later release needs (my interpretation). Related: [[no-release-until-pipelines-verified]], [[pr-merge-is-andys]].
