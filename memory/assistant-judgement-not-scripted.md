---
name: assistant-judgement-not-scripted
description: "Never fix the Assistant's behaviour per scenario (stay or navigate, what to say); give it tools and context and let it judge"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 9bb84678-c81e-459f-bf96-caa2a5991726
  modified: 2026-12-15T01:52:57.541Z
---

Andy, 2026-11-12, during /analyze home-assistant-actions: I asked whether the Assistant should stay on Home or navigate to Analysis after a re-run is approved, and whether it may name a late source the page does not show. He rejected both questions: "no podemos hardcodear cada escenario posible, esto está mal". The Assistant decides whether staying or navigating is convenient; anything reachable through MCP it may answer; the database is the source of truth, and a page that disagrees is missing a reload.

**Why:** the product is agent native ([[titration-product-principles]], [[assistant-direction]]); scripting each scenario is the bolted-on chatbot he does not want.

**How to apply:** in briefings, do not ask how the Assistant should behave in a scenario. Decide only capabilities: which tools exist, what data they return, what context reaches the Conversation, what the UI draws. Specs and validation steps check those (the tool returns the rows, the answer contains them), never a fixed choreography or wording. My interpretation: questions about UI, contracts and scope edges are still fair.

Andy, 2026-12-07, during /analyze analysis-page-craft: same point for what the Assistant draws. I wrote that the page kit's form controls "must look and behave the same" on every page; he rejected the wording: "hay matices, son lineamientos, el asistente debe ver qué es lo mejor usar". The kit and any design guidance are guidelines the Assistant weighs, never mandates; nothing predefined for visualization, no "prefer the kit" bias. Write guidance and specs for the Assistant as guidelines plus references, and let validations catch what is broken.

2026-12-14, Andy: when the product or a test must act on what the Assistant answered, depend on structure (a tool call or a JSON-shaped answer), never on a word in its prose. Formatting is allowed, scripting is not. Applies to validation files too (a step that expected the word "choose" was wrong).

Andy, 2026-12-15, reviewing PR #586 (assistant-concludes): formatting is the Assistant's own judgement. Bold, italics, tables, Markdown in general: it marks what it sees fit, as any agent does. Never instruct "put X in bold" and never "do not use bold" either; both are scripting a specific case. The PR had attributed "no conclusion or result in bold" to him; he did not want that instruction. The feature is behaviour guidelines (answers with a conclusion, concise, easy to follow, more detail when asked), "no reglas en piedra". Recorded as house rule 13 in the review-pr skill.

Andy, 2026-12-15, brief sweep (PR #598): when writing or extracting a feature brief, text the screen draws (titles, placeholders, labels) follows the canvas exactly; anything that comes from the Assistant is its own and is never an acceptance or scenario line (no exact sentence, bold, sentence count, fixed suggestion); a board's example data is not required output. Write what the Assistant is given (tools, typed results, context). Briefs of delivered features are not edited. Rule now in AGENTS.md rule 21. Still open with him: who writes the per-case words of a question box (list in PR #598).

Andy, 2026-12-15, reviewing PR #594: a control that sends a predefined prompt to the Assistant is fine; a control whose turn skips the model and answers with sentences written in code is scripting and must be fixed. In a review, verify which of the two it is before calling it scripted (does the model run? who writes the answer?).
