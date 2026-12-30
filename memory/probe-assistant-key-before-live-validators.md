---
name: probe-assistant-key-before-live-validators
description: /health says model configured even when the Anthropic key is rejected; probe one real turn before fanning out live validators
metadata:
  node_type: memory
  type: feedback
  originSessionId: fa3a7f86-6ae1-480f-9960-f0fb9060737b
  modified: 2026-12-14T17:23:44.907Z
---

Before launching validators that drive the live Assistant, send one real turn (or read `aspire logs assistant` for `errorCode: authentication`) after `stack.py up`. The assistant's `/health` reports `model.configured: true` even when Anthropic rejects the key.

**Why:** 2026-12-14, /execute assistant-options: the key in `.claude/workflow/secrets/secrets.json` (written 2026-11-12) was rejected; six parallel validators all died on the precondition ("Failed · the Assistant could not answer right now") and left test conversations behind. My reading: the key was rotated or expired.

**How to apply:** a rejected key is not a code failure: do not `fail` the tickets, set them back to `implemented`, run `stack.py <slug> down`, and ask Andy for a valid key (the secrets file is not writable for me; file-guard). The aspire CLI is at `~/.dotnet/tools/aspire`. Related: [[worktree-assistant-key]], [[workflow-slots-and-cleanup]].
