---
name: canvas-publish-without-asking
description: "When a feature adds something new, publish it to the design canvas and delete the temporary proposal canvases myself; do not ask Andy for a go-ahead"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 2b1a4841-df4b-4f12-8ba9-292160879fc6
  modified: 2026-12-09T03:18:25.461Z
---

When a feature adds boards (something new in the product), I update the design canvas with them and delete the temporary proposal canvases, as part of the work, without asking for a go-ahead.

**Why:** on 2026-12-09, after `/close-issue report-artifact`, I told Andy I still needed his go-ahead to publish the report boards to "Titration · conversation first" and to delete "Report · proposal 2026-12-07". He did not understand what I was waiting for: "Si es algo nuevo que estamos añadiendo debes actualizar los canvas con ello y borrar los temporales". The canvas publish had been left "owed" across several features for the same reason.

**How to apply:** once the boards are folded into the repo sources and the check is clean, publish to the canvas in the same run (no "publishing is owed" lines in `03-artifacts.md` or the briefs), and delete the proposal canvas once its decisions are in the repo. The delete tool still shows Andy its own confirmation. My interpretation: this covers the canvases of the feature in hand, not deleting other artifacts.

How the publish is done (2026-12-09): the canvas is a claude.ai artifact made from the Design type; `get_artifact` with the URL gives the slug, then `publish_files` mode patch with every file of `docs/design/mockups/conversation-first/project/` as `project/<name>`, `remove` for retired boards, `shared_live: public` and `artifact_title`. Take the sources from `origin/main` (`git archive` into the scratchpad), not from a stale checkout. The `project/ds/` files live only on the canvas; leave them. Then a small docs PR marks the version published.

Related: [[publish-to-canvas]], [[undrawn-ui-options-in-canvas]], [[canvas-proposal-quality]].
