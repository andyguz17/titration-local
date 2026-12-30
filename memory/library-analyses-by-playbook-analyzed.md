---
name: library-analyses-by-playbook-analyzed
description: "library-analyses-by-playbook closed 2026-12-15 - PR #622 merged; boards L4-L10 published as canvas version 84; validation pitfalls"
metadata:
  node_type: memory
  type: project
  originSessionId: e15f61c8-95a1-4eed-a2c8-c3e4aaf22122
  modified: 2026-12-15T21:52:02.929Z
---

Closed 2026-12-15: PR #622 merged, 10/10 tickets, manual 4/4, slot 6 free, card in Done. `library-reports-tab` is Ready.

Boards L4 to L10 are on the canvas "Titration · conversation first" since version 84 (2026-12-15); nothing owed. See [[canvas-publish-without-asking]] and [[canvas-publish-is-ours]].

Owner decisions: the tab Reports works with today's table until `library-reports-tab`; By date shows the same six columns with no playbook (Andy chose the cleaner table over a Playbook column).

**Why:** nobody loses the way to their reports; a clean table over one more fact.

**How to apply (pitfalls for the next validations):**
- `lib.py` in the feature folder is stale: since PR #613 a report needs an analysis with at least one part, so its test pages need an `<AnalysisPage>` with a block (409 `analysis-has-no-parts`).
- A 404 of `/api/assistant/turns/turn-.../suggestions` on an opened analysis or report comes from made-up turn ids in test data, not from the product.
- Two validators that run `dotnet test` on the same project at once collide on the build: run them one after the other.
- Compare the app with the boards at 1440, and look at 1280 and 1024 and dark too: the tickets passed their steps with columns clipped.
- The folder tab is shared with [[playbook-studio-tabs-analyzed]]; whichever merges second checks `folder-tabs.tsx`, its test and the ui README. See [[mockup-is-guide-use-logic]].
