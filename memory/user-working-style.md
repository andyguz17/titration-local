---
name: user-working-style
description: "How Andy communicates and wants Claude to orchestrate work on Titration (Spanish chat, English deliverables, head + mechanical subagents)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 89260866-7a3d-4708-a3de-14f9e91b56ee
  modified: 2026-10-08T18:04:30.584Z
---

Andy writes in Spanish and expects replies in Spanish; all deliverables (docs, briefs, mockup copy) are in English. He wants Claude to be the head: product thinking, decisions and review come from Claude; subagents (Sonnet 5.5 for mockups and long writing, Explore for research) do mechanical work, and the quality of their prompts is Claude's responsibility.

**Why:** The team and the existing design doc work in English; Andy prefers Spanish for conversation. He explicitly asked for a head/orchestrator pattern with clear subagent briefs.

**How to apply:** Reply in Spanish, write files in English. Before deep work, confirm the global map in a short checkpoint; he prefers clarifying questions to be asked plainly in prose rather than through multi-choice prompts when he wants to add nuance (he rejected AskUserQuestion three times to clarify in free text). See [[titration-design-phase]].
