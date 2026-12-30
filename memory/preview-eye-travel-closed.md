---
name: preview-eye-travel-closed
description: preview-eye-travel (issues 776 and 778, PR 789) merged and closed 2026-12-23; what was left open and one stack.py pitfall
metadata:
  type: project
---

PR #789 merged 2026-12-23 (7f7d4bdab), one PR for #776 and #778. Canvas v99 carries its boards; v100 belongs to [[study-resources]].

Left open: reload while options are being added (row 376 of `docs/design/05-pending.md`), whether the eye of an option travels (row 375).

Pitfall: `stack.py` does not shift the postgres guard ports 22191 and 20129 per slot, so two stacks up at once collide.
**Why:** seen while validating beside another feature's stack; not fixed, Andy did not ask for it.
**How to apply:** if a stack fails to come up beside another, check those two ports first.
