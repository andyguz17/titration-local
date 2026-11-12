---
name: no-magic-number-caps
description: Andy rejects arbitrary visible caps (e.g. "first 500 rows"); long lists render what is on screen (virtualization) or paginate, never a magic number
metadata:
  type: feedback
---

When a long result must stay responsive, Andy does not want a fixed visible cap chosen in a briefing ("show the first 500 rows" was rejected on 2026-11-05 as a magic number, and 500 as "still excessive"). Preferred: render only what is on screen (virtualization) or, failing that, pagination; any remaining transfer problem gets its own tracked issue (#116 for rows served in windows).

**Why:** a number the person sees is an arbitrary product decision nobody drew; virtualization adds nothing visible and keeps the artboard look (see [[ux-rules]], [[titration-product-principles]]).

**How to apply:** in briefings, do not propose "first N rows" options; propose virtualization first, pagination second (pagination needs undrawn controls, rule 10), and open a GitHub issue for the follow-up the person wants tracked.
