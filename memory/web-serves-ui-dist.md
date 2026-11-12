---
name: web-serves-ui-dist
description: "The running web resolves @helios/ui from packages/ui/dist; stack.py up does not rebuild it, so rebuild after any packages/ui fix before a browser validation"
metadata:
  node_type: memory
  type: project
  originSessionId: e034061e-0661-41b3-b042-671f9c0ea918
  modified: 2026-11-11T02:38:50.639Z
---

Seen 2026-11-10 (/execute code-editor-assist): a validator failed a browser step twice on a fix that was already committed, because `apps/web` imports `@helios/ui` through `packages/ui/dist` (package.json exports) and `stack.py <slug> up` does not rebuild that folder. The `dist` only held what an earlier implementer's check had built.

**Why:** a stale `dist` looks exactly like a code failure and burns implementer attempts.

**How to apply:** after an implementer touches `packages/ui` and before a browser validator, run `pnpm --filter @helios/ui build` in the worktree (5 s) and grep `packages/ui/dist` for a symbol of the fix. Do not count a browser failure against the ticket until that is checked. Also: from a worktree session the feature folder under `<root>/.claude/workflow/features/` cannot be written (file-guard blocks sed, Edit is refused by worktree isolation), so corrections to a stale validation.md go in the validator prompt. Related: [[playwright-driver-script]], [[validation-file-pitfalls]].
