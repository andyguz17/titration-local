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
