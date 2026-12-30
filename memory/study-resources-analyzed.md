---
name: study-resources-analyzed
description: "Study resources and open flags (issue 780) — analyzed 2026-12-22, slug study-resources, slot 2, 6 epics / 18 tickets; proposal canvas still to fold and delete; next is /execute study-resources"
metadata:
  node_type: memory
  type: project
  originSessionId: 212a0204-b83c-4639-b550-f785249a6d3c
  modified: 2026-12-22T19:06:35.761Z
---

Issue #780 (Study shows the views, calculations and SQL queries a Conversation made, used and reused). /analyze done 2026-12-22: slug `study-resources`, branch `feat/study-resources`, worktree `.claude/worktrees/study-resources`, slot 2 (web 5374, assistant 3200), first commit df3a2a45a (pending rows 375-379). Card of #780 put on the board, In progress, on Andy. Feature folder: 6 epics, 18 tickets (design 2 · record 2, both L · reads 5 · rules 1 · open flags 3 · screens 5). The agreed contract is in the workflow brief's "Contract" section.

**Decided by Andy (2026-12-22):**
- Scope grew inside the same issue, on purpose ("no queremos un issue propio… si lo delegamos puede ser olvidado"): a page of one view across Conversations (where referenced, how often), and open flags.
- Flags are not a fixed list: fixed rules + an agent through the Study connector + a person by hand ("Flag this step"), free kinds, removable. "El agente tiene la misma capacidad que el usuario", no job and no model on the server. This amends ADR 0052 (connector was read-only, rules only).
- "Needs attention" on the first page is one flat list: no urgency groups, no zero rows, no "Everything" row; the flag colour is the urgency.
- The Conversation section is two groups in words plus the moments in order ([[study-screens-read-as-a-story]]).

**Owed by me during /execute:** after ticket 01/01 publish the conversation-first canvas (next version) and delete the proposal canvas "Study · proposal 2026-12-22" (https://claude.ai/artifact/FdjsSrrJ62wnFk5rEPfhqQ, slug 768122ea-2ce0-4cc3-9fb4-be52a78cba47). Proposal sources: `.claude/workflow/features/study-resources/proposal/` (`build.py` patches the current boards; `shots.py` renders stills locally with a small stand-in for the canvas runtime, `uv run --with playwright`).

Pitfall met: a publish to the proposal canvas landed over a version I had not made (someone or something saved in between); told Andy, no loss reported. Related: [[assistant-study-analyzed]], [[canvas-publish-without-asking]].
