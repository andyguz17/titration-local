---
name: pr-needs-hand-test
description: A pull request not tested by hand is never merged; the review asks the author to test or to update the description
metadata:
  type: feedback
---

A pull request that was not tested by hand cannot be merged. When its "Tested by hand" section says it was not done or is out of date, the review asks the author to test it or to update the description, whichever is missing.

**Why:** Andy, 2026-12-16, on PR #584, whose description said "Not done yet" while it was open for review.

**How to apply:** check that section before approving in /review-pr; the testing is the author's, not ours. See [[pr-merge-is-andys]].
