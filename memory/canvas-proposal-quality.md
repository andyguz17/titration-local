---
name: canvas-proposal-quality
description: A proposal canvas must look finished and product-grade before Andy sees it; check the generated artboards actually contain the new CSS (runpy copies globals) and keep notes out of the artboard
metadata:
  node_type: memory
  type: feedback
  originSessionId: bce60659-9b61-4d0b-83be-92f1b625aaa7
  modified: 2026-10-21T02:48:16.287Z
---

On 2026-10-20 the first proposal canvas for the Assistant working states was published with none of its new styles: the generator loaded `build_shell.py` through `runpy.run_path`, which returns a *copy* of the module globals, so appending to `g['CSS']` changed nothing in the rendered pages. Andy's reaction: "no es tu mejor trabajo, estéticamente no se ve nada bien, letra grande que no se distingue entre respuesta de un agente o espera, desestructurado, diseño muy pobre para el producto".

**Why:** Andy reviews design in the canvas and judges it as the product; an unstyled draft reads as poor design, not as a bug.

**How to apply:** when a proposal reuses another module's generator, inject extra CSS into the rendered output (replace `</style>\n</helmet>`) and `grep` the generated `.dc.html` for a new class before publishing. Status lines must be visibly different from answers (smaller, muted, spinner); explanations go in frame titles and the reply, never inside the artboard; show the new state next to a finished turn so it reads in context. See [[publish-to-canvas]], [[gradual-walkthrough]].
