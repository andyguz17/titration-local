---
name: plans-reserved-like-plan-mode
description: "Andy 2026-11-23 — no Plan/Approve by default in the conversation-first product; work just flows, the Assistant asks when in doubt, Plan is reserved like Claude Code's plan mode"
metadata:
  node_type: memory
  type: project
  originSessionId: 101aad53-8a88-406f-8cc8-523eb97a297d
  modified: 2026-11-23T23:51:52.428Z
---

Andy, 2026-11-23, during `/analyze analysis-artifact` (question: must a Plan be approved before an analysis is made or changed?): Plans and confirmations are reserved for situations that specifically need them, "like plan mode in Claude Code". Otherwise the request simply flows in the conversation, at most with a question when the Assistant has doubts. He sees a Plan as good when several things are asked at once and analysis pages are being designed, which "usually does not happen day to day".

**Why:** the client demo showed people do not read "Create analysis?" prompts; a draft lives in its conversation and breaks nothing shared ([[product-flip-chat-first]]).

**How to apply:** this supersedes the "one plan, one confirm before any change" default in [[assistant-direction]] (ADR 0020 point 1) and pending row 248 for making and changing artifacts. Do not plan features with a mandatory Approve step for drafts. When the Assistant uses a Plan is its judgement, not scripted per scenario ([[assistant-judgement-not-scripted]]). My reading, not his words: an explicit plan-mode switch for the person was not asked for and is not drawn.

Same day, later: asked "the agent should be smart enough to know when plan mode is needed, or what do you recommend?" and added that when we design how the agent operates I must help make the best decisions (give a recommendation with reasons, not only defer to the Assistant's judgement). My recommendation, which I gave him: judgement decides "is this request big or ambiguous enough for a Plan"; code, not judgement, enforces confirmation on shared or irreversible actions; the person can always ask for a plan in words. This refines [[assistant-judgement-not-scripted]]: do not script per-scenario behaviour, but do propose the operating scheme (tools, guard rails, defaults).
