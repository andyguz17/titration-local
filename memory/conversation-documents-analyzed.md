---
name: conversation-documents-analyzed
description: "conversation-documents CLOSED 2026-11-24: PR #417 merged, slot 2 free, card Done; issues #411 #412 stay open; Andy's decisions and the pitfalls of the run"
metadata:
  node_type: memory
  type: project
  originSessionId: 62870ebb-04c5-4c24-8223-bef498c35a0c
  modified: 2026-11-24T00:03:33.881Z
---

CLOSED 2026-11-24: PR #417 merged, manual validation 5/5 pass, worktree, branch and volumes removed, slot 2 free, issue #377 closed, card Done, roadmap row Shipped. What follows is the record of the run.

`/analyze conversation-documents` finished 2026-11-23/24. Worktree `.claude/worktrees/conversation-documents` on `feat/conversation-documents` (commits 692c5b3c pending rows 256-258 + brief `planned`, 8c189430 design fold). Slot 2 (web 5374, titration 5362, assistant 3200, Storybook 6206). Roadmap take is PR #413 (Andy merges), issue #377 assigned, card In progress. Next: `/execute conversation-documents`.

Andy's decisions: (1) no Word/Excel, note "PDF, image or text", issue #411; (2) a page link opens the document ON THE RIGHT of the conversation with the cited passage highlighted (his idea, over my recommended browser tab); one thing on the right at a time, everything opened there has its row/chip in the conversation, Close brings back the one before; tabs deferred to issue #412; (3) a document lives as long as its conversation; (4) several documents per message (10); (5)-(6) states drawn and accepted as proposed; (7) Attach on Start works the same as in a conversation. This feature builds the right-hand panel frame (`ArtifactPanel`) before `analysis-artifact`.

Design fold done in the session: proposal canvas (deleted) folded into "Titration · conversation first" version 47 (64 boards, C9-C20 new); that publish also carried what conversation-page owed (C1, C2, C8, S14), so nothing is owed any more.

Pitfalls of the run:
- I asked the "what does the link open" question in text first; Andy stopped me ("necesito ver el canvas y saber a qué te refieres"). Point at the existing artboard AND draw the options before asking anything visual ([[undrawn-ui-options-in-canvas]]).
- A new Design canvas cannot reuse the orb `/_blob/` id of another canvas: copy the asset with `asset: true, from_url, asset_ids` and use the new id.
- `conversation-first/gen/build_all.py` crashed on main for a board with no `min-height` (Start-To-Conversation-Grid); fixed in the layout loop on this branch.
- The validator agent has no `mcp__playwright__browser_file_upload`; epics 03 and 04 need it (asked Andy at handover; do not add a tool to an agent because a subagent asked).
- `@helios/ui` already has a `DocumentView` (reading grid of the earlier pages): the new one is `DocumentViewer`.
- A `cd` into a subfolder in a compound Bash command moves the session's working directory; end with a lone `cd <root>`.

Related: [[conversation-page-analyzed]], [[mockup-is-guide-use-logic]], [[git-identity-dev-worker3]], [[feature-board]].

- /close-issue from the worktree session: `ExitWorktree keep` first, then `git worktree remove`; `branch -d` refuses while local main is behind, so `git merge --ff-only origin/main` in the clean main checkout before it (never `-D`).
- In a worktree session a compound command that mixes heredoc python, state.js and git is refused whole: one plain command per call, and delete test conversations BEFORE `stack.py down`.
