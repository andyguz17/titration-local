---
name: review-author-fixes
description: In a /review-pr, "arregla" or "corrige" means ask the author in a comment; the reviewer never edits the branch
metadata:
  type: feedback
---

In a pull request review, the fixes are asked of the author; I never make them. "Arregla" about a finding means "leave it as a comment for the author".

**Why:** on PR #609 (2026-12-16) I read "Arregla menos la prueba de css" as an order to me and committed the fixes locally; Andy: "Debes pedirlo al autor no tu".

**How to apply:** no edits or commits on the branch under review; put the finding in the list of comments and wait for his yes. Written in the review-pr skill, section 5. See [[review-first-pass-thorough-then-validate]].
