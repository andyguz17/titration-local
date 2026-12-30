---
name: mockup-is-guide-use-logic
description: "Undrawn functionality is not missing functionality: mockups leave flows out because they are not closed yet; reason about the feature, keep what works, do not ask keep/retire/design per undrawn piece (2026-11-23)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 387b6b17-e151-4230-ba15-e7fbfa8162b7
  modified: 2026-11-23T14:12:16.962Z
---

Andy (2026-11-23, briefing of `conversation-page`, after I asked three questions in a row of the form "this is not drawn in the new artboards: keep, retire or design now?" for Plans, starters and the slash menu): "hay cosas lógicas, mucha de la funcionalidad no está dibujada porque hay flujos que no están cerrados, debemos tener lógica al entender el feature, no simplemente basarnos ciegamente en el mockup, porque es una guía no un escrito en piedra".

**Why:** the conversation-first mockups draw the main path only. Plans, confirmations, questions from the Assistant and slash commands were absent from every artboard, yet he wanted all of them kept as they work today. Treating "not drawn" as "undecided" produced questions whose answer was obvious to him.

**How to apply:** in /analyze, when existing functionality has no artboard in a newer design, assume it stays, carried with its existing components, and raise a pending row for the redraw; state it as a given instead of asking. Ask only where logic does not settle it (a real behaviour choice, a scope edge). My interpretation: this does not license inventing new visuals in code (AGENTS.md rule 10 still holds for genuinely new screens); it is about not discarding or stalling on what already exists. Related: [[artboard-copy-is-guidance]], [[briefing-questions-concrete]], [[paint-disabled-until-live]].

**Added 2026-12-14 (Andy, /analyze assistant-options):** resolving briefing questions by logic is good, but say so explicitly. I had announced "about 8 questions", asked 2 and folded the rest into a "givens" list; he asked what happened to the others. **How to apply:** when the announced count shrinks, say "N asked, M settled by logic" and list each settled one with its answer, so he can reopen any.
