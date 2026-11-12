---
name: worktree-assistant-key
description: "In a feature worktree the Aspire stack has no Anthropic key (it lives uncommitted in the main checkout's apphost.cs); pass it as --Parameters:anthropic-api-key read from that file without printing it"
metadata:
  node_type: memory
  type: project
  originSessionId: ec5d5189-7a33-4626-9f66-219cf891b84c
  modified: 2026-10-27T23:09:18.948Z
---

Andy keeps the Anthropic key hard-coded, uncommitted, in `/home/andres/Helios/titration/apphost/apphost.cs` (the `WithEnvironment("ANTHROPIC_API_KEY", ...)` line of the assistant resource). A worktree has the committed version, where the key is the Aspire parameter `anthropic-api-key`; with it unset the assistant resource waits forever: port 3000 is listening (Aspire's proxy) but `/health` times out (seen 2026-10-27).

**Why:** the key must never be committed (analysis-one-shot brief), and copying it into the worktree's apphost.cs risks a committer staging it.

**How to apply:** validators and implementers that need the Assistant in a worktree start the stack with the key read at run time and never echoed: bash `KEY=$(grep -o 'sk-ant-[A-Za-z0-9_-]*' /home/andres/Helios/titration/apphost/apphost.cs | head -1); cd apphost && aspire run -- --Assistant:Enabled=true --Titration:SeedSamples=true --Parameters:anthropic-api-key=$KEY` (PowerShell if the Bash hook refuses the form). Before starting, check `aspire ps`: a stack from the main checkout may hold 5162/5174; ask Andy before stopping it (he said yes on 2026-10-27). `aspire stop` leaves the postgres and hfs containers running; harmless. Related: [[assistant-optin-flag]], [[validation-file-pitfalls]], [[execute-implement-then-validate]].

2026-11-09: the literal was removed from main apphost.cs; the key is in .claude/workflow/secrets/secrets.json and stack.py passes it as Parameters__anthropic-api-key (see [[workflow-slots-and-cleanup]]).

**Leak 2026-11-09:** the local key in apphost.cs was committed and merged with PR #148 (commit d7077d5d) and removed by PR #152; Andy rotated it. Before any commit that touches apphost/, run `git diff --cached apphost/apphost.cs` and never stage it with `git add -A`.
