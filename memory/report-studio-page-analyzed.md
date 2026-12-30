---
name: report-studio-page-analyzed
description: "report-studio-page closed 2026-12-16 (PR #642 merged, card Done, slot 8 free); pitfalls of a long /execute with main moving under it"
metadata:
  node_type: memory
  type: project
  originSessionId: 01db686a-18b8-4d73-846e-93030c058a9a
  modified: 2026-12-16T15:17:51.336Z
---

Closed 2026-12-16: PR #642 merged, worktree and volumes removed, slot 8 free, board card (a draft titled `report-studio-page · …`, no issue) moved to Done; #603 and #604 closed. Canvas v80 published and proposal canvas deleted during /execute.

Andy's decisions from the briefing: a version made by hand stores data (action + block title) and the web composes "Removed · <title>"; a text is a block with the same bar; the Assistant's text edited by hand becomes "Typed by you"; #603 was epic 01. Later, from main's #620 (#604 with Alvaro): the title is edited in place on the page, no version.

Pitfalls seen (my reading):
- main moved five times during one /execute; every merge brought conflicts in ROADMAP.md, 05-pending.md row numbers, 03-artifacts.md and the brief. Fetch main before each phase and right after CI goes green, and tell Andy to merge soon.
- A worktree session cannot write `.claude/workflow/features/`; fix stale validation steps in the validator's prompt (I edited specs with python before learning that; don't).
- Closing the browser during an Assistant turn stops the turn: live validators keep the page open until it ends.
- Full test suites under a load of 60+ give fake reds (web suite, code tools 10 s timeout); rerun calm with the log kept before failing a ticket.
- Things validators missed and a careful look found: the block bar reachable only on a lucky mouse path, keyboard Tab into a figure's iframe, and moved figures marked hung (iframes reload when React moves them). Ask for straight-line mouse paths, keyboard and repeated moves in UI validations.

Related: [[canvas-publish-without-asking]], [[execute-merge-main-before-validating]], [[data-healthy-before-validators]].
