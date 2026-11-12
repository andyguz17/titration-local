---
name: pr-merge-is-andys
description: "The file-guard hook blocks `gh pr merge`; Andy merges every PR himself, I only get it green and ask"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e5a61314-ab5d-4b4c-8561-7e7aee4619bd
  modified: 2026-11-06T21:30:09.297Z
---

`gh pr merge` is blocked by the file-guard hook ("el usuario fusiona los PR"), seen 2026-11-06 on PR #140 during the v0.1.8 release.

**Why:** merging to main is Andy's decision, same spirit as never committing to main (rule 19) and the PR #96 merged-by-mistake episode.

**How to apply:** get the PR green and mergeable, then ask Andy to merge it (he can run `! gh pr merge <n> --merge`). Never try to merge, never route around the hook. Related: [[commits-git-user-only]], [[reversible-git-just-do-it]].
