---
name: overlapping-merged-pr-planned-feature-wins
description: "When a peer PR merged to main reworks what a planned feature is building, compare quality first; the planned feature stays the base and only real improvements are ported"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b257f251-9af4-4408-8f43-839ebafdc350
  modified: 2026-12-21T22:58:25.776Z
---

On 2026-12-21, during /execute library-split-and-assistant-focus, main received PR #755 (auto-scroll, #728) and PR #756 (What it saved, #727) by Gordex2014 (Álvaro), which Andy merged without noticing they reworked epics 03 and 04 of the feature in progress (36 conflicting files). Andy asked first to compare code quality of both sides; then decided: "usa el nuestro como principal. Este feature debe ser el principal, lo hemos planeado con más tiempo y son los fixes requeridos", porting any improvement from the merged PR.

**Why:** the planned feature carries the brief's decisions and live-validated fixes; a parallel rework merged by accident should not silently replace it.

**How to apply:** when merging main reveals a duplicate implementation, stop, run a read-only comparison (behaviour vs brief, quality, coupling), report it, and by default keep the planned feature as base, porting the other's concrete improvements; the PR description says which parts of the merged PR it replaces. Related: [[execute-merge-main-before-validating]], [[review-settle-by-logic]].
