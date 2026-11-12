---
name: artboard-copy-is-guidance
description: "Artboard texts are design guidance, not stone; never ship copy that is no longer true, prefer the honest shorter version and raise a pending row (2026-10-26)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5ace5030-87d9-456e-8bce-3bfd09ef12d0
  modified: 2026-10-26T19:42:31.805Z
---

Andy (2026-10-26, briefing of `assistant-selection-ask`): "Muchas cosas de los artboards simplemente son textos/mocks, no están escritos en piedra, son lineamientos de diseño que siempre van a poder ser cambiados por algo que mejore la UI/UX. Siempre somos transparentes, reales y no inventamos/mentimos acerca de nada."

**Why:** mockup copy was written for one sample document (e.g. "Rewrite it for the executive briefing", "a rewrite comes back as a proposal in the block"). Later decisions (pending rows 13, 114) can make a sentence false; copying it would promise something the product does not do.

**How to apply:** when artboard copy is stale or sample-specific, use the brief's shorter wording or drop the false sentence, record the choice in the feature brief and add a `docs/design/05-pending.md` row so the artboard is updated. Never invent new copy in code (AGENTS.md rule 10); the choice is between what exists. Related: [[ux-rules]], [[canvas-proposal-quality]].
