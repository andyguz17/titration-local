---
name: assistant-study-analyzed
description: "Study (issue 753, draft PR 758) — record of every Assistant turn with content, insights by urgency, three screens and a read-only MCP; analyzed 2026-12-21, slug assistant-study, slot 3, 6 epics / 19 tickets, next is /execute"
metadata:
  node_type: memory
  type: project
  originSessionId: c25d6b23-64bd-4278-a492-98fbdd3a6ac0
  modified: 2026-12-22T01:49:49.523Z
---

Issue #753 (created 2026-12-21): keep a record with content of every Assistant turn and study it. /analyze started the same day; slug first proposed as `assistant-study-record`.

**Decided by Andy (2026-12-21):** built here, no Langfuse/LangSmith/Phoenix; content is recorded, no NDA concern in the pilot; every pilot on titration.heliossoftware, open access until auth exists; goes in ROADMAP as a feature with its card on Andy, In progress; a Conversation the person deletes stays in the record, marked; retention 90 days, configurable; an MCP so Claude or ChatGPT can study the record on a subscription instead of API tokens (he raised it; I proposed read-only, replacing the range export; not explicitly confirmed).

**Design approved** ("me agrada como está, con esto podemos proseguir; ya construido lo pulimos más"), on the proposal canvas "Admin · proposal 2026-12-21" (https://claude.ai/artifact/XCrLE5ukat55U2jUJMnSqV, slug f499be2c-d93e-40c5-8d3b-b67deef2a228), generator and stills in the session scratchpad `p3/gen.py` (may be gone: the canvas is the copy). One flow, own tab "Study" (name provisional), not Admin:
1. Study: coloured KPIs with week sparks; left rail "Needs attention" with six insights in three urgency groups (Urgent rose: Guessed a column, No answer · Watch amber: Slow, Asked again · Note grey: Context wasted, Cache lost); right, the week as a grid of squares, one per question, a block per day, shade = wait, picked insight lights its squares in its urgency colour, hover readout; below, Conversations with flags, most urgent first.
2. One Conversation: rail with its insights and its questions; layered chart of how the context grew (instructions, tool definitions, questions and answers, tool results, documents), the picked point broken down in one bar, cache reused vs paid.
3. One question: two lanes in time (Assistant, Tools), ten numbered steps, hover preview, the picked step with what it thought, sent and got back.
Insights come from fixed rules, never a model. Words are plain: question, the person waited, never turn/cycle/trace.

**Why:** to see what pilots do and improve the Assistant; today telemetry is content-free (ADR 0018) and off on the deployed host.

**How to apply:** still owed before code: fold the boards into the conversation-first canvas and a design brief for a new module, an ADR amending the content-free rule, the split into features, ROADMAP rows and the board card. See [[proposals-new-design-charts-first]], [[canvas-publish-without-asking]], [[product-roadmap]].

**Analyzed 2026-12-21 (same session):** Andy wants ONE feature in ONE pull request, name "Study" confirmed, the MCP in scope: a logs MCP for outside agents, not the Assistant's tool service, exposed through titration.heliossoftware.com (the web already forwards `/api/assistant/*`, so `/api/assistant/study/mcp` needs no proxy change). Slug `assistant-study`, branch `feat/assistant-study`, worktree `.claude/worktrees/assistant-study`, slot 3 (web 5474, assistant 3300), draft PR #758 (Closes #753) opened early at his request so nobody overlaps; card of #753 on the board, on him, In progress. First commit ded35c3b4 is the feature brief `docs/modules/13-study/assistant-study/brief.md`. Feature folder: 6 epics, 19 tickets (design and decisions 2 · record 5 · reading and export 4 · insights 2 · screens 4 · connector 2); the approved proposal sources are copied to the feature folder under `proposal/`.

**Closed 2026-12-22:** PR #758 merged, /close-issue done (slot 3 free, worktree removed, card Done, #753 closed). Still owed after the close: publish the Study row to the canvas as **version 95** (94 was taken and published by assistant-options-carousel; I renumbered when resolving the merge, Andy not yet confirmed) and delete the proposal canvas; local branch `feat/assistant-study` left because `branch -d` refuses while local main is behind origin ([[main-checkout-live-stack]]). Workflow pitfalls met: a validator that runs `pnpm --filter @helios/ui build` while the stack is up leaves the web at 500 until a restart (tell validators never to build); the file-guard blocks Bash writes into `.claude/workflow/features/` from a worktree session.

Owed by me during /execute (see the line above for what is still open): after ticket 01/01, publish the Study boards to the canvas "Titration · conversation first" and delete the proposal canvas (slug f499be2c-d93e-40c5-8d3b-b67deef2a228). Pitfalls met: the file-guard hook refuses `2>/dev/null`, and `mkdir` with a relative path after `cd` (use absolute paths); `git commit` needs `-c user.name/-c user.email` here ([[git-identity-dev-worker3]]).
