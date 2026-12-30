---
name: demo-polish-issue-671
description: Issue 671 in PR #674 (draft, 2026-12-17), one single PR by Andy's decision; my validation and benchmark done, his manual round one scenario at a time is pending; pitfalls of measuring the Assistant
metadata:
  type: project
---

Branch `fix/671-demo-polish`, PR #674 (draft), worktree `demo-polish-671`, slot 8 (stack down, volumes kept). Benchmark artifact: https://claude.ai/artifact/PvLxFEXfucq47D72armKQr. Release v0.2.7 waits for it.

Andy's decisions: a single PR for everything; after my own validation he runs a SHORT manual round on his own machine, few scenarios, given to him ONE at a time ("pega esto, dime si pasa").

Open: his manual round; TPAD v9 never measured; showing options one by one as they are ready is the next gain and has no board; the wording of the unknown-address page and of "Choose a task to open it." are mine, to be confirmed.

Pitfalls learnt:
- Sonnet 5.5 returns text written beside a tool call as reasoning: an answer must never share a message with a tool call.
- When a tool is not used, read the model's reasoning in `conversation_state`: previews were skipped because it did not know whether the tool returned rows. Fix the tool, not the wording.
- Fewer rounds made it quote figures from the page's picture; give it the rows.
- A baseline must run on the same stack and data: `git checkout --detach origin/main` in the worktree keeps the port shift, then restart titration, mcp and assistant. A playbook published in a test changes the next measurements.
- Parallel requests per option are not faster (plan 33 to 36 s first).
- The feature folder of the workflow cannot be created by me (file-guard): ask Andy for the `!` command.
- `gh pr edit` fails on projectCards: use `gh api -X PATCH .../pulls/N -F body=@file`.

Related: [[manual-validation-condensed]], [[assistant-judgement-not-scripted]], [[workflow-slots-and-cleanup]], [[plan-before-acting]].
