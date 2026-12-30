---
name: data-healthy-before-validators
description: Validation starts only when the system AND its data are healthy; I load the sample through HIE myself after stack.py up and never ask Andy to intervene for data
metadata:
  node_type: memory
  type: feedback
  originSessionId: 58805e2d-b250-404c-9f63-129a4a6705d4
  modified: 2026-12-15T00:37:43.416Z
---

After `stack.py <slug> up`, a fresh slot has an empty HFS: `up` reports "healthy" from the services' /health only and loads no hospital data. Before any validator runs I load the sample through HIE myself (`pnpm --filter @titration/fhir-load load --hie http://localhost:<slot hie port>`, hie = 5171 + slot*100) and check that HFS answers patients (`GET <hfs>/Patient?_summary=count` total > 0). Only then, plus the model-key probe ([[probe-assistant-key-before-live-validators]]), do validators fan out.

**Why:** 2026-12-15, /execute assistant-more-options: I launched ten validators after probing only the key; eight died on "the Organization has no data" and I then asked Andy what to do. His answer: bring the system up, provision data through HIE even if it is a small data set, he should not have to intervene for the data load, and validation happens after system and data are healthy; "no creo que esto sea algo trivial".

**How to apply:** data health is a precondition I own in every /execute and /manual-validation, never a question for Andy. A validator that fails on missing data is an environment failure, never a ticket failure. Same session, two more facts: (1) the feature folder under `<root>/.claude/workflow/features/` is not writable from a worktree session (file-guard blocks `sed`; do not go around it with python or heredocs): a stale validation step is corrected in the validator's prompt, as [[loads-through-hie-analyzed]] already says; (2) `stack.py` does not shift the page-renderer host port 3001 (nor the dashboard OTLP 21233), so a slot stack collides there with a main-checkout stack: report it, the helper is not mine to edit from the worktree.

Related: [[workflow-slots-and-cleanup]], [[no-titration-seed-data]], [[rule-missed-fix-the-workflow]].
