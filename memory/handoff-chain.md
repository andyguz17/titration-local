---
name: handoff-chain
description: Process for the Titration design refinement: one module per session, document decisions in the module brief (Decision log) and in 05-pending.md; HANDOFF files retired 2026-10-19 and docs/process removed later that day: state lives only in briefs, 05-pending and READMEs; nothing workflow-like in the repo
metadata:
  type: project
---

Titration design refinement runs as a chain of sessions (set 2026-10-08). Each session refines one block with Andy (walkthrough, feedback, revise artboards). When the block is closed: (1) document in `docs/design/modules/<module>/brief.md` a link to the Claude Design artifact, a short summary, and a walkthrough explaining why each decision was taken (kept simple, for context); (2) send Andy a HANDOFF message with enough context for a fresh agent to refine the next module, which in turn does the same for the one after. Order: Shell+Home → Analysis → Report → CDS → Data → Admin.

**Why:** Andy wants fresh-context agents per module and wants decisions recorded for context, not long docs.

**How to apply:** Anything raised in a session that belongs to another block goes as a row in `docs/design/05-pending.md` (the cross-session pending list); each session reads it first and closes its rows. Do not start the next module in the same session. The HANDOFF must carry: artifact URLs and how to republish from `docs/design/mockups/`, the decisions so far, the UX rules ([[ux-rules]]), the walkthrough method ([[gradual-walkthrough]]), the product principles ([[titration-product-principles]]) and the sample data in `00-product-map.md` §8.

Update 2026-10-19: the per-session `HANDOFF-*.md` files in the repo root were deleted during the monorepo scaffolding ([[repo-scaffolding]]). What they carried now lives in the repo: `AGENTS.md` (rules), `docs/README.md` (reading order), the module brief with its "Decision log" table, `05-pending.md`, and the `.agents/skills/` (design-brief, refine-canvas, mockup-artboards). `docs/process/` (session-method, canvas-sharing, NEXT) was removed on 2026-10-19 at Andy's request: it was one team's workflow ([[repo-non-opinionated]]). A fresh agent starts from AGENTS.md and the briefs; the walkthrough method stays in my memory ([[gradual-walkthrough]]), not in the repo. Session state for me goes in memory, never in a repo file.
