---
name: assistant-judgement-not-scripted
description: "Never fix the Assistant's behaviour per scenario (stay or navigate, what to say); give it tools and context and let it judge"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 9bb84678-c81e-459f-bf96-caa2a5991726
  modified: 2026-11-12T16:00:18.172Z
---

Andy, 2026-11-12, during /analyze home-assistant-actions: I asked whether the Assistant should stay on Home or navigate to Analysis after a re-run is approved, and whether it may name a late source the page does not show. He rejected both questions: "no podemos hardcodear cada escenario posible, esto está mal". The Assistant decides whether staying or navigating is convenient; anything reachable through MCP it may answer; the database is the source of truth, and a page that disagrees is missing a reload.

**Why:** the product is agent native ([[titration-product-principles]], [[assistant-direction]]); scripting each scenario is the bolted-on chatbot he does not want.

**How to apply:** in briefings, do not ask how the Assistant should behave in a scenario. Decide only capabilities: which tools exist, what data they return, what context reaches the Conversation, what the UI draws. Specs and validation steps check those (the tool returns the rows, the answer contains them), never a fixed choreography or wording. My interpretation: questions about UI, contracts and scope edges are still fair.
