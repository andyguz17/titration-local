---
name: titration-product-principles
description: "Andy's product stance for Titration (2026-10-08): keep roles from the design doc, start simple and grow in steps, agent integration must feel native (never a bolted-on chatbot), capabilities = tool list"
metadata:
  node_type: memory
  type: feedback
  originSessionId: cd142428-0114-4678-80b6-a0b3f64412bf
  modified: 2026-10-08T18:36:32.195Z
---

Andy confirmed the product map on 2026-10-08 with three rules: (1) keep the six roles/personas because they come from the design document, but ship simple and staged, never hyper-complex at the start; (2) the LLM integration must feel natural inside the app, explicitly not "an app with a chatbot plugged in"; (3) the agent's capabilities are a tool list: add a tool to add a capability, remove one to remove it, so "what the agent may do" is a configurable policy (Admin 6.5 Assistant capabilities + per-module action catalogs), not a fixed design rule.

**Why:** He wants a good product built in steps, and the agent-as-peer idea is the differentiator; a sidebar chatbot would undermine it.

**How to apply:** In every brief and mockup, place assistant affordances where the work happens (per block, page header, ⌘K), show agent work as app content, and include the action catalog table. Prefer fewer complete cards over greyed-out stubs. See [[titration-design-phase]] and [[user-working-style]].

Stated by Andy 2026-11-12 (`/analyze report-assistant`), as general rules:
- One standard across modules: two modules never reach the same thing in two ways (e.g. Report must use Analysis's unsaved changes + leave guard + explicit save, never autosave; the person has full control of saving).
- The Assistant does what a person can do by hand, through the same paths; no logic bound specifically to the agent (it biases its behaviour). The fewer specific rules the better.
- Never build temporary functionality to cover something a later feature brings; it is fine for a version to lack it (e.g. Report with no Save until the save feature lands hours later).
- The product does not enforce business judgement: it makes things known (e.g. a number without a source gets a distinct underline) and never blocks; the team decides in review. A link can count as a source.
**How to apply:** in briefings, state these as givens instead of offering options that break them; my own reading is that a recommendation that adds a module-specific mechanism or a block will be rejected.

2026-12-15 (review of PR 582), restated by Andy as a rule: the Assistant can do exactly what the person can do. If the person has no way to do something on a screen (no Save to Library or Create report inside the playbook studio), the Assistant must not be able to do it either; the block lives in the tool or the service, never in a sentence of a skill. See [[assistant-no-negative-history]].
