---
name: library-split-and-assistant-focus-analyzed
description: "2026-12-21 /analyze of issues #724 #726 #727 #728 in ONE pull request (#754 draft), slot 1; decisions and what is owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 26bb95aa-5052-4443-a2fc-f33789b15f01
  modified: 2026-12-21T19:36:02.677Z
---

Andy asked to fix #724, #726, #727 and #728 in one session and **one pull request** (draft #754, branch `feat/library-split-and-assistant-focus`, worktree under `.claude/worktrees/`, slot 1, web 5274). #725 left out: Gordex2014 fixes it in PR #752.

Decisions (2026-12-21): button "Save" (not Save to Library); a reopened conversation shows its end, like Claude/ChatGPT/Gemini/Grok; menu New conversation · Search (disabled) · Playbooks · Reports · Analyses · Tasks, label "Analyses"; context bubble over the composer with **no ×** and **nothing under sent messages** ("complejidad innecesaria"), look A = accent tint, never grey (grey read as disabled to him).

Owed during /execute: after epic 01, publish "Titration · conversation first" and delete the proposal canvas "Library split and message context · proposal 2026-12-21" (slug 0d720819-aa2e-42ce-953b-419d3009e916); sources in the feature folder `proposal/`.

Pitfall: from a session whose cwd is the worktree, file-guard refuses writes into the main checkout's `.claude/workflow/features/`; `cd` back to the main checkout in its own command first. Related: [[canvas-publish-without-asking]], [[follow-working-assistants]], [[undrawn-ui-options-in-canvas]].
