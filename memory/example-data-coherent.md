---
name: example-data-coherent
description: example data of a playbook preview may be invented but its figures must agree with each other; every playbook has a Preview, made-here ones included
metadata:
  type: feedback
---

Example data (the Preview of a playbook) is invented but coherent: totals equal the sum of their parts, percentages follow from the counts beside them. Decided by Andy on 2026-12-17 reviewing PR #667.

**Why:** an example that contradicts itself makes the playbook look wrong to the person deciding whether to install it.

**How to apply:** recompute the example files in a review. Every playbook has Preview, those made by the Organization too: the Assistant writes their example while building, unseen by the person, and a missing one is a publish gate like the Guide's. "Example data" at the top right is the only mark; no "example" under each number. Related: [[no-mocks-no-magic-strings]], [[assistant-judgement-not-scripted]].
