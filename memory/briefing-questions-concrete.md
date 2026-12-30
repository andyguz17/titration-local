---
name: briefing-questions-concrete
description: "/analyze opens with a for-dummies explanation of the feature, then few short questions that open with what the person sees; only things worth deciding"
metadata:
  node_type: memory
  type: feedback
  originSessionId: af6dabef-c3c8-4cde-adc3-05a56615dc9b
  modified: 2026-12-14T22:57:33.591Z
---

In `/analyze tasks-assistant` (2026-11-12) Andy answered two briefing questions with "no entiendo, explícame for dummies" / "explícame en cristiano". Both questions led with mechanism ("how a proposal is born", "the sources line only names runs") instead of what he would see.

On 2026-12-14 (`/analyze assistant-more-options`) he made it a rule and asked to write it into the skill: the first step is to explain what the feature is about, for dummies; then the questions. "No queremos preguntas complicadas, no queremos inundarnos con texto por montones, solo realmente cosas que valen la pena decidir y que sean fáciles de entender." The analyze skill (`.claude/skills/analyze/SKILL.md`, steps 1 and 3) now carries both paragraphs.

**Why:** he decides from the product's behaviour, not from the architecture; an abstract or long question costs a full extra turn, and a flood of text hides the few real decisions.

**How to apply:**
- Before any question: a short for-dummies explanation of the feature (today / after / one product example), then how many questions are coming.
- Ask only what he would notice in the product and logic cannot settle; settle the rest myself and list it at the end ([[mockup-is-guide-use-logic]]).
- Each question: a short product example ("you ask X, the Assistant answers Y; the question is what shows under it"), options as what he sees in each, recommendation first. Mechanism only as the one-line cost of an option. No more than one screen.
- An analogy helped (the waiter who waits vs. leaves a note). My interpretation: he also prefers the standard existing mechanism over a bespoke one even when it drifts from the canvas ("buscamos una aplicación estándar"), see [[assistant-direction]].

2026-12-17: one question per message, never several at once ("es abrumador"), and each with a visual aid sent as a PNG (SendUserFile): the board cropped with the exact spot marked, or the options drawn side by side. Render an HTML from the scratchpad with headless google-chrome.
