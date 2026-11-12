---
name: reversible-git-just-do-it
description: "Andy wants routine git (revert local edits with a saved patch, merge main, resolve doc conflicts, push) done by me without asking; keep the ask only for truly unrecoverable actions (2026-11-06)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7ad54f54-5618-4e20-b503-0372de8145e4
  modified: 2026-11-06T16:00:14.758Z
---

On 2026-11-06, after I asked Andy to run `git checkout -- <8 files>` himself (citing the "destructive git is for Andy" rule) and explained a merge conflict at length, he answered "Porque no corres tú el comando?" and "Simplemente debemos pull main y resolver conflictos, no veo qué es lo complicado".

**Why:** the rule in [[tests-deterministic-platform]] was about unrecoverable history rewrites, not about discarding a local patch I had already saved to the scratchpad, nor about an ordinary merge of main. Over-asking and long explanations cost him more than the risk.

**How to apply:** save a patch first when discarding local edits, then run the revert, the merge, the conflict resolution (docs: keep both dated notes, ours first) and the push myself, and report in a few lines. Ask only before history rewrites on shared branches, force pushes, or deleting things that cannot be rebuilt. Related: [[commits-git-user-only]], [[local-delivery-workflow]].
