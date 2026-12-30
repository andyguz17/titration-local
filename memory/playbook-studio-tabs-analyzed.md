---
name: playbook-studio-tabs-analyzed
description: "playbook-studio-tabs closed 2026-12-16 — PR #626 merged; studio boards published as canvas version 87"
metadata:
  node_type: memory
  type: project
  originSessionId: d91cc41b-5961-4739-b860-255d5bb1fb20
  modified: 2026-12-15T19:44:56.611Z
---

**State 2026-12-16:** closed. PR #626 merged, worktree, branch and volumes removed, slot 9 free, card in Done. The studio boards are on the canvas since version 87 (2026-12-16); nothing owed.

The board card was a draft item titled "<slug> · ..." with no issue: the /close-issue filter "(`slug`)" does not find it.

First manual round failed: the Conversation beside the studio listed "Version 2", "Version 3" of inner analyses. The ticket validations only read the panel: for a rule about the whole screen, check the Conversation too.

`/analyze playbook-studio-tabs` done 2026-12-15. Worktree `.claude/worktrees/playbook-studio-tabs`, branch `feat/playbook-studio-tabs`, slot 9 (web 6074).  Closes issue #602.

Andy's decisions:
- One version number for a playbook, the one people install ("Version 1.0.0 · draft"). He questioned the board's private counter ("Version 3"): what is published is what people see, no personal versions that confuse. The list of a draft's changes exists only to undo, without numbers.
- A copy of an installed playbook is a new playbook with its own versions.
- Past four tabs, the one picked from "3 more" takes the fourth tab.
- The playbook starts from a copy of the saved analysis: I derived it from his rule that saved work has its own versions; he did not choose it in words, he approved the plan that said so.

**Why:** the boards P5/P6 said otherwise, so the tickets win over the old boards until epic 01 folds them.

**How to apply:** `pb.py` in the feature folder makes the validation data; it works against the stack (probed 2026-12-15). Pending rows 344-346 (340-343 were taken by two open branches: check for collisions when merging main). The studio label and the folder tab are shared with `report-studio-page` and `library-analyses-by-playbook`. After epic 01, publish the canvas ([[canvas-publish-without-asking]]).

Option pictures without a canvas: staging of `docs/design/mockups/reference_shots.py` plus a small DOM edit in Playwright gave three PNGs in minutes. Related: [[undrawn-ui-options-in-canvas]], [[playbook-studio-analyzed]].
