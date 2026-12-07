---
name: analyze-from-old-worktree-session
description: "/analyze started in a session still inside a previous feature's worktree: exit it (keep) and create the new worktree from main without asking (2026-11-23)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 387b6b17-e151-4230-ba15-e7fbfa8162b7
  modified: 2026-11-23T14:24:42.808Z
---

When `/analyze` runs in a session that is still isolated in an earlier feature's worktree (left there by `/execute`), the isolation refuses `git worktree add` and writes under `<root>/.claude/workflow/features/`. Andy (2026-11-23, `conversation-page`, when I stopped to ask): "sal del worktree y crea el tuyo propio en base a main, vamos ese es el protocolo estándar".

**Why:** each feature gets its own worktree from `origin/main`; leaving the previous one on disk is harmless.

**How to apply:** call ExitWorktree with `keep` (never `remove`; removal belongs to `/close-issue`) at the start of `/analyze`, say so in one line, and continue. Related: [[local-delivery-workflow]], [[worktree-session-env-prefix]].
