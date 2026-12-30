---
name: export-matches-screen
description: A PDF export carries exactly the results on screen, earlier versions included, even when newer data exists
metadata:
  type: feedback
---

Export PDF gives exactly what the person has on screen, also on an earlier version and also when newer data has arrived since. Decided by Andy on 2026-12-18 while reviewing PR #721.

**Why:** if the file differs from the screen it creates distrust; a person who exports an old version has a reason for it. Working with the most recent data is still the preference for screens, never something the export does on its own.

**How to apply:** an export never recalculates nor reads other results than the ones shown. Rule 29 of the local /review-pr skill. Related: [[review-settle-by-logic]], [[assistant-transparent-sources]].
