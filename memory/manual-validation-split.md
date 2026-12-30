---
name: manual-validation-split
description: "In /manual-validation, Claude runs backend-only scenarios itself; Andy is only asked for UI scenarios; never ask to stop OviGen"
metadata:
  node_type: memory
  type: feedback
  originSessionId: bd37ca48-adb6-4441-857f-a9a4b48b0e22
  modified: 2026-12-18T03:35:44.668Z
---

During `/manual-validation`, run backend-only scenarios (curl, files, tests, service health, OpenAPI) myself and record the result; involve Andy only for scenarios that need looking at the UI.

**Why:** Andy, 2026-10-21: "esta validacion manual realizala tu si es puro testing de backend, solamente invocame cuando tengamos que testear en la parte de la UI". He also refused stopping OviGen for an `aspire run` scenario: OviGen is an independent process.

Extended 2026-10-29: "Puedes realizar toda la validacion manual tu? ... a menos que encuentres un bloqueo real no deberias necesitar mi ayuda". So run everything I can verify myself (gh, docker, curl, Playwright for simple UI looks) and involve Andy only on a real blocker; the ci-cleanup release rehearsal (tags, Release, install smoke, v0.1.0) was done entirely by me.

Confirmed 2026-12-08 (analysis-page-craft, epic 07): after I ran the scenarios and still asked him to look and give the verdict, he answered "Debes validarlo tu no yo". The verdict is mine too, even for an epic he failed before on looks: judge the screenshots, record pass/fail, stop the stack.

Third reminder 2026-12-18 (assistant-question-box): I followed the /manual-validation skill text ("the person verifies... you tell them what to do") and handed him S1; he answered "Debes correr la validación manual tú". This memory overrides the skill's wording: from the first scenario, drive the web with the Playwright MCP myself (viewport 1440x900), create the preconditions through the product, and give him only the final table.

**How to apply:** walk the epics; execute every scenario I can and report pass/fail in one line; ask Andy only when something truly needs his hands or his decision. A scenario that needs OviGen stopped (Aspire binds 3000/5174) is "not executable" on this machine, never ask him to stop it. Related: [[ovigen-ports-off-limits]], [[local-delivery-workflow]].
