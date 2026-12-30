---
name: no-mocks-no-magic-strings
description: Product code never holds mocked data, examples or magic strings that are sent or compared; a button may send a predefined prompt, the model still answers
metadata:
  type: feedback
---

Andy, 2026-12-15, reviewing PR #594: "no guionizamos nunca, no tenemos por qué hardcodear cosas, no podemos mandar o comparar cadenas mágicas". A button that sends a predefined prompt to the Assistant is fine; comparing that text to switch behaviour, or answering with sentences written in code, is not. In the same breath: product code carries no mocked data and no examples, ever; the data is loaded on deploy.

**Why:** the product is agent native ([[assistant-judgement-not-scripted]]) and its data always comes from the deploy load ([[no-titration-seed-data]], [[no-legacy-data-wiped-on-deploy]]).

**How to apply:** in a review these are findings to fix, not points to discuss; all code-quality findings are fixed without asking him. When existing code already does a job (a parser, a rule), the change must reuse it.
