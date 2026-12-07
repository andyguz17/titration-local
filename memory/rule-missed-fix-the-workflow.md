---
name: rule-missed-fix-the-workflow
description: "When a repo rule was not applied (e.g. ROADMAP.md not marked on ship), Andy wants the cause found and the workflow enforced, not just a corrective PR"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d68f7cb0-c734-4760-b960-5a54cdc096a9
  modified: 2026-11-23T16:43:14.277Z
---

2026-11-23, after PR #393 (`conversations-page`) merged with its `ROADMAP.md` row still 🔨 In progress: I started a corrective docs PR and Andy stopped me: "no es cuestión de corrección con un PR, es cuestión de por qué la regla no se aplicó, debemos enforzar esto en nuestro workflow".

**Why:** a one-off fix leaves the hole open for the next feature; the rule lived only in ROADMAP.md's own text and a PR-template checkbox, and the committer answered "N/A".

**How to apply:** when a rule of the repo turns out not to have been applied, first say where in the workflow (skills under `.claude/skills`, agents, CI) it should have been enforced and why it was not, propose the enforcement, and only then fix the instance. Enforce in the local workflow (agents and skills under `.claude/`), not with new CI checks or scripts in the repo: Andy had me close PR #399 (a roadmap check in CI) the same day, "prefiero no complicar el repo con estos checks"; a check that parses docs can break CI and adds upkeep. Present the plan and wait ([[plan-before-acting]]). (My reading: applies to any repo rule, not only the roadmap.)
