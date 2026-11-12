---
name: repo-non-opinionated
description: Andy's rule (2026-10-19) that the Titration repo documents facts and rules only, never anyone's workflow; personal agent files, memory, session notes and handoffs stay local; skills are repo procedures, not personal habits
metadata:
  type: feedback
---

On 2026-10-19 Andy asked to delete `docs/process/` ("es algo muy del workflow que tenemos ahorita") and set the rule: every document in the repo is informational, a rule to keep the repo healthy, never opinionated about how a person or agent works. Each developer uses whatever workflow they like, locally. Agent memory, session notes, handoffs, task boards and provider settings (`.claude/`, `.cursor/`, `CLAUDE.local.md`) are git-ignored (AGENTS.md rule 6).

**Why:** several colleagues with different agents will share the repo; workflow documents would override the rules or dirty the guidelines and hurt velocity.

**How to apply:** never write a NEXT/handoff/session file in the repo; keep my own state in memory. When I add a skill, it must be a procedure the whole team follows (how to wire Aspire, how to refine a canvas), not my method ([[gradual-walkthrough]] stays in memory). Candidate still in the repo: `apps/mvp/docs/04-orchestrator-playbook.md` (demo session workflow) — flagged to Andy, not removed (other session owns apps/mvp). See [[repo-scaffolding]], [[handoff-chain]].
