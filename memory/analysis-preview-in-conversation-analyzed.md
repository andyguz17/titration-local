---
name: analysis-preview-in-conversation-analyzed
description: "PR #659 merged 2026-12-16, three board cards Done; issues #660 #661 open; pitfalls of live preview validations and of delivering against a release deadline"
metadata:
  node_type: memory
  type: project
  originSessionId: 37949089-6bc1-4abf-a364-1aa964358107
  modified: 2026-12-16T19:11:09.537Z
---

Closed 2026-12-16. PR #659 shipped `conversation-turn-summary`, `analysis-preview-in-conversation` and `analysis-add-from-preview` as one atomic thing (Andy's decision: Add never reaches main empty). The eye stays disabled until `analysis-preview-full-size` ([[paint-disabled-until-live]]).

Left open: #660 (no "What changed" list when a turn changes an analysis made in another conversation, already so before), #661 (the travelling copy shows placeholders). Not in an issue: after Take it out the conversation does not scroll fully to the new tag. Seen once and never explained: an analysis about 2 min on its loader after a reload, on a busy machine; 30 of 30 timed loads fine later.

**Why:** Andy decided mid-execution that it had to enter a release within the hour; it merged about 70 minutes later.

**How to apply (validating anything with previews):**
- A preview exists only with the analysis open: reopen a conversation with `?analysis=<id>`, not the bare address.
- "How are we doing on ..." often answers in prose with no analysis: ask "Make an analysis of ...". Ask for a breakdown the page lacks; the Assistant rightly refuses to duplicate a part.
- Never hard-code version numbers in scripts; read them.
- `nest start --watch` restarted the Assistant twice while another worktree was installing dependencies, stopping live turns (cause likely, not proven).
- A validator with leftover background work cannot hand back a second report: run its script myself.
- To save time: merge main in an isolated worktree while validators run, push it as a draft PR so CI starts, then restart the stack on the merged code with `down --purge`.
- The `titration` CI job takes 34 to 45 min. CI does not run on pushes to main; the release tag runs everything. Two PRs merged together are untested as a pair: run web check and test on main.

Related: [[execute-merge-main-before-validating]], [[data-healthy-before-validators]], [[validation-file-pitfalls]].
