---
name: home-assistant-actions-analyzed
description: "home-assistant-actions analyzed 2026-11-12 (slot 4, 3 epics, 9 tickets); Home canvas v7 not yet published, proposal canvas to delete; next /execute"
metadata:
  node_type: memory
  type: project
  originSessionId: 9bb84678-c81e-459f-bf96-caa2a5991726
  modified: 2026-11-12T16:34:43.333Z
---

`/analyze home-assistant-actions` done 2026-11-12. Feature folder `.claude/workflow/features/home-assistant-actions/`, worktree `.claude/worktrees/home-assistant-actions`, branch `feat/home-assistant-actions`, slot 4 (web 5574, titration 5562, assistant 3400, hie 5571, postgres 5832). 3 epics, 9 tickets (4 M, 5 S). First commit 43d3df1f: Home canvas v7 / brief v4 sources, ADR 0014 note, feature marked planned.

Decisions by Andy: tools ship now with the general user as in Tasks (no role/person filter until identity); the Assistant is not scripted ([[assistant-judgement-not-scripted]]); the same three starters for every Home row; no "open" tool (Shell `navigate`), no new re-run tool (Plan + `titration_re_run`).

Open at hand-over:
- DONE 2026-11-12: Home v7 published to the original canvas (8 boards plus the repo design-system files, which also reconciled the 2026-10-21 Home changes), second commit 37017f19, proposal canvas deleted. Not seen rendered by me.
- New Home boards inherit "Riverside feed" from H1 (vocabulary: source).
- `mockup-artboards` skill table still says the Home generator loads nothing (it now reads `shell/Assistant-Slash.dc.html`).
- The four validations that use the Riverside failed run (01/02, 02/02, 03/02 and the precondition) must run one at a time; the `PSQL` container lookup and the catalog JSON shape in the validation files are my guesses, fix them if stale.

Next: `/execute home-assistant-actions`. Related: [[workflow-slots-and-cleanup]], [[undrawn-ui-options-in-canvas]].
