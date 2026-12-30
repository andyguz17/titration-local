---
name: no-legacy-data-wiped-on-deploy
description: "Everything stored today is wiped on each deploy, so features never need migrations or compatibility for old saved data"
metadata:
  node_type: memory
  type: project
  originSessionId: db901fa4-ea42-4a02-9083-5926dbe4f0fc
  modified: 2026-11-10T17:31:04.316Z
---

Andy, 2026-11-10 (during /analyze of issues #115/#106): "todo lo que hoy existe es borrado en el deploy, no habrá datos viejos". The deployed stack is reseeded on every deploy at this stage of the product.

**Why:** I asked whether already-saved one-line chart specs needed a migration; the question was moot.

**How to apply:** do not propose data migrations, backfills or compatibility paths for previously saved content, and do not ask about them in a briefing. Fix the seed/sample sources instead so fresh deploys are born right. My interpretation: this holds while the product is pre-MVP; re-check once real hospital data is kept between releases (see [[product-roadmap]]).

Andy, 2026-12-15, reviewing PR #594 (migration 057 backfilled old reports): confirmed and widened. "No hacemos migraciones": there is no backward compatibility with earlier versions today, and nothing may be modelled around earlier versions (no backfills, no compatibility readers, no "copies kept before X" code paths). Migrations of data will probably start when QA or UAT environments hold functional data, which is not the case yet. In a code review a backfill or legacy path is a finding to fix, and the review comment saying so must be left on the pull request.

2026-12-15 (review of PR 582): the same holds for local dev and for validators. A migration that deletes or rewrites old rows "so a local stack does not fail on read" is rejected: locally the docker volumes are dropped and built clean, otherwise we simulate something that never happens in production. A load-time check for a shape the product used to have (`reports-not-held`) is also removed: "no tiene sentido revisar algo que ya no va a pasar".

2026-12-17 (review of PR 584, playbook matched by name when an analysis has no playbook id): a record missing a field the product now requires is not a case to handle; it gets deleted and should never appear. If a shipped playbook is what is left behind, the playbook itself is updated in a following pull request; the code never adapts to it.
