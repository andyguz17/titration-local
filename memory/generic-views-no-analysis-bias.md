---
name: generic-views-no-analysis-bias
description: "Seeded views and the deploy must be generic (one per FHIR resource type), never shaped for TPAD or any single analysis; specific views come later from Explore"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 58e1c8d0-a5bd-40ed-afde-7e9a6f4e5f39
  modified: 2026-11-12T16:46:19.153Z
---

Andy, 2026-11-12 (while deciding the switch of the seed to TPAD v5): nothing in the deploy, the seeded views or the product may be hard-coded around TPAD or any one analysis. The Analysis page runs any kind of analysis and must not be biased. The seeded views are generic: one per FHIR resource type, standard fields, neutral names, no row filters, no dataset-specific extensions. What defines an analysis (a "stay", a "lab order", pending at discharge) lives in the analysis's own blocks. `v_pending_at_discharge` leaves the seed.

**Why:** the Assistant should be as intelligent as possible, abstracting and generalizing over the data instead of being steered to one analysis. Andy says this was decided some time ago (he recalls an ADR; I found none with that literal rule on 2026-11-12, the feature should record it).

**How to apply:** never propose view filters, columns or seed content justified by one analysis (my first proposal did and he corrected it). Specific views are the user's, created in Explore; later the Assistant may notice data it reads constantly and propose a view (future, not now). First iteration = generalization; optimizations come after. Related: [[no-titration-seed-data]], [[assistant-judgement-not-scripted]], [[titration-product-principles]].
