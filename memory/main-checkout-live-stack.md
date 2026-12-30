---
name: main-checkout-live-stack
description: Before fast-forwarding main in the main checkout, check whether Andy's stack (5174) runs from it; moving main under it left the app blank on 2026-12-17
metadata:
  type: feedback
---

Do not fast-forward `main` in the main checkout while a stack runs from it (web on 5174, cwd `apphost/`). To explore current code, read `origin/main` with `git show` / `git grep` instead.

**Why:** on 2026-12-17, during /analyze, a fast-forward of 117 commits changed the web source under the running dev server while `packages/ui/dist` stayed old: blank page, "does not provide an export named ...". The services kept running the code from before.

**How to apply:** check port 5174 first. If it happened already: `pnpm --filter ./packages/ui run build`, check the page loads, and tell Andy to restart the stack. Related: [[web-serves-ui-dist]], [[parallel-stacks-temp-ports]].
