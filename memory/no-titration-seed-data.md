---
name: no-titration-seed-data
description: "Features never seed Titration data (analyses, runs, reports); only the HFS load of the deploy is seeded; missing data shows the empty state"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8afaf738-7540-458a-ac26-a4ab81ccdc4e
  modified: 2026-11-11T16:43:56.555Z
---

Andy, 2026-11-11, during /analyze report-workbook: when I proposed seeding a stored TPAD run so the sample report had numbers, he refused. "No queremos mentir ni sembrar data": the only seeded data is what the deploy loads into HFS. No analyses, runs, reports or anything else of Titration itself gets seeded by a feature.

**Why:** seeded product data is a lie about what happened (a run nobody executed, a report nobody wrote).

**How to apply:** in /analyze never propose seeds, fixtures-as-migrations or sample rows for Titration tables, even when a feature brief asks for one (report-workbook's brief asked for the Q3 2026 Executive Briefing seed; dropped). When the data does not exist the page shows its empty state. Validations create their own data through the product (run a real analysis, create the report) as preconditions. My reading: existing sample migrations (Northgate analyses) are not mine to extend; whether they get removed is Andy's call. Related: [[no-legacy-data-wiped-on-deploy]].
