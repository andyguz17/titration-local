---
name: execute-merge-main-before-validating
description: "In /execute, fetch and merge origin/main before the validation phase, not at PR time; plus validator pitfalls seen on conversation-page"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 56b83412-422b-4867-bd52-2d4b42bd1203
  modified: 2026-11-23T18:24:15.832Z
---

My own lesson from /execute conversation-page (2026-11-23), not an instruction from Andy: the branch was 44 commits behind origin/main when the PR step ran (conversations-page had merged meanwhile). The merge conflicted in 21 files, changed behaviour, and forced a second validation round of 9 tickets on a recreated stack.

**Why:** validating before merging main validates a tree that will never ship; several sessions build features in parallel ([[workflow-slots-and-cleanup]]), so main moves during a long /execute.

**How to apply:**
- When phase A ends (before `stack.py up`), have the committer run `git fetch` and report how far behind main the branch is; if it conflicts, give the merge to an opus implementer (merge left uncommitted, committer concludes it) and only then validate.
- A merge that renames or adds migrations needs `stack.py <slug> down --purge` before `up`, then reload the FHIR sample (`packages/fhir-load` generate + load, a fresh slot has none).
- Validators cannot write `.playwright-mcp/*.mjs` through heredocs that contain URLs (sandbox refuses, "too complex to verify"); on a rerun tell them to reuse the earlier round's scripts or use `node --input-type=module -e`. Scripts that take the sentence through an env var (MSG) must be given the corrected sentence explicitly.
- Validation sentences must be real questions and multi-step when a Plan is expected (a one-step change gives a Reject/Accept confirmation); an HFS SQL answer never carries a data date (`hfs_run_sql` sends `AsOf: null`).
- The feature folder under `<root>/.claude/` is not editable from the worktree session: pass spec/validation corrections in the subagent prompt.
