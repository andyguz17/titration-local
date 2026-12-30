---
name: assistant-question-box-analyzed
description: "Five features in one PR (question box, opens saved, asks which saved, playbook auto name and details, publish asks); executed 2026-12-17, PR #715 CI green; next /manual-validation"
metadata:
  node_type: memory
  type: project
  originSessionId: de22fb01-bf77-4cf4-a6be-3f3e4f88e050
  modified: 2026-12-18T05:24:36.134Z
---

Slug `assistant-question-box`, branch `feat/assistant-question-box`, worktree `.claude/worktrees/assistant-question-box`, slot 9, 5 epics / 18 tickets. Executed 2026-12-17: all 18 validated (4 rounds), main merged twice, PR #715 open, CI green. The five board cards are DraftIssues (no issue number): the PR closes nothing; move them by hand at /close-issue. Owed: canvas v92 (P8 Details without the Guide) publish; PR "Tested by hand" still pending. Manual validation 2026-12-18 (run by me): epics 01 and 04 pass; 02, 03 and 05 fail (studio of a new playbook opens a saved Library analysis; row date off by a day for the UTC zone; Publish failed with playbook_files_invalid without a product failure line; header stays "waiting for N answers" after answering). Fixes landed (09cd39dc9, bfe633bb5, 420a52bc4, 0c2d43f85); manual re-run 2026-12-18 (by me): 02, 03 and 05 pass, so all five epics pass. PR #715 merged 2026-12-18; closed the same day (worktree and branch removed, slot 9 free, five draft cards Done, roadmap rows Shipped). Still owed: canvas v92 publish. Pitfall: the Conversations page rows do not open on click; to reach one, read the id from the row's React fiber and go to `/conversations/<id>`.

Owner decisions (full table in the feature's brief.md): "Something else…" only in boxes with a foot; no extra Plan after the box; the Guide is NOT shown in Details; assumptions asked once, at Publish; Save as playbook brings the Assistant in. Settled in /execute by logic: turn lines of the playbook name come from the Assistant's own turn facts (not titration changes); "Call it X" by the person counts as the person's name; main's `no_example` gate follows L14 (does not refuse, the Publish turn writes the example); open-different rows = every saved analysis of the playbook, filled by the product.

**Why:** two other sessions were planning parts of this; Andy moved everything here.

**How to apply:** pitfalls seen: (1) a Nest provider imported with `import type` boots as `Function` and the assistant never listens: stack.py says "not healthy after 30 min"; read `~/.dotnet/tools/aspire logs assistant` before blaming ports. (2) stack.py still checks `ingest` and the python-runtime, both gone from the apphost; harmless. (3) The first turn of a new conversation is sent from Start, so client tools must be registered in Shell, not only on the Conversation page. (4) Validation preconditions with simple counts ("by gender") get text answers: ask "Make me an analysis of …, with a table and a chart"; the sample has no condition or medication records. (5) Andy authorized cleaning every titration process on the machine and gave a new Anthropic key (stored in `.claude/workflow/secrets/secrets.json`). Related: [[assistant-judgement-not-scripted]], [[data-healthy-before-validators]], [[probe-assistant-key-before-live-validators]].
