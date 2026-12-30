---
name: assistant-transparent-sources
description: The Assistant may always name the true source of a number (playbook, calculation, table, column); only inventing a source is forbidden
metadata:
  type: feedback
---

The Assistant is transparent about where a number comes from: if it comes from a playbook, a calculation, a table or a column, it can say so. It must never invent a source (a playbook, data or an origin that is false).

**Why:** Andy, 2026-12-16, reviewing PR #584: its skill told the Assistant to write nothing about playbooks when there was none and to keep field names out of the answer. He sees that as restricting true answers, not as a guardrail; a guardrail protects the person.

**How to apply:** in reviews and when writing the Assistant's files, remove instructions, brief lines and tests that forbid a true statement about the source; keep the ones against inventing. See [[assistant-judgement-not-scripted]] and [[assistant-no-negative-history]].
