---
name: show-marked-screenshots
description: Andy cannot open the canvas; every visual point is shown as a screenshot with the exact spot highlighted, board and app side by side
metadata:
  type: feedback
---

Andy, 2026-12-15 (review of PR #592): "no tengo acceso al canvas, debes mostrarme un screenshot resaltando lo que quieres mostrarme". Naming a board or sending it whole, unmarked, is not enough.

Confirmed the same day on the first one sent this way ("así me agrada, siempre debes mandarme los findings de esa forma"): design on top with the right state in green, app below with the problem in red, then a short text that reads the two marks, what to ignore in the capture, where it is, and one question.

**Why:** he cannot check the board himself and should not have to hunt for the difference in a full page.

**How to apply:** one image per finding, board and app together, the spot outlined in colour with a short label. A pull request with `apps/web/frame-test/app-mocks.ts` can be captured without a stack: git archive to a temp folder, pnpm install, build ui, `vite build --mode frame-test`, vite preview on a spare port, a temporary Playwright spec. Related: [[undrawn-ui-options-in-canvas]], [[board-vs-app-review-rule]].
