---
name: failures-always-told
description: An action that fails always tells the person, and opening the thing it was about says why; never a silent return to the first state
metadata:
  type: feedback
---

When an action a person started fails, the product always notifies it, and opening the item shows the reason.

**Why:** Andy, 2026-12-16, reviewing PR #644: Install in a playbook row failed with no word and opening the playbook erased the reason; "de otra forma estamos a ciegas".

**How to apply:** check every action that can be started away from its detail (rows, strips, Start). It is rule 25 of /review-pr. Related: [[review-check-boards-before-asking]].
