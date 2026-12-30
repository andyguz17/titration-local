---
name: assistant-no-negative-history
description: Never tell the Assistant what it cannot do or what the product used to allow; write its files and tool descriptions as if the removed thing never existed
metadata:
  node_type: memory
  type: feedback
  originSessionId: 913810e5-23e0-4b93-ab9d-36ba67fe2df6
  modified: 2026-12-15T12:31:09.277Z
---

Andy, 2026-12-15, reviewing PR 582 (`playbook-analyses-only`): the PR removed reports from playbooks and then filled the Assistant's skills and tool descriptions with "a playbook holds no report", "a report is never a piece", "say that a playbook holds analyses only…". He rejected it: "no tiene sentido decirle al assistant restringirle algo que de por sí no puede hacer… imagina que nunca pusimos reportes en playbooks, probablemente nunca hubiéramos escrito esto en un skill… es como darle conocimiento de que en algún momento reportes se podían añadir… deberíamos indicarle cómo debería comportarse, las limitantes le darán las descripciones de tools".

**Why:** a negative instruction about something the agent would never have tried creates a needless bias and leaks product history into its context.

**How to apply:** when a capability is removed, delete its mentions from the Assistant's files and tool descriptions and describe what exists, positively. Test each sentence: would it have been written if the removed thing had never been built? Limits come from the tools themselves (their parameters and descriptions of what they do), not from prohibitions. Added as house rule 15 of `.claude/skills/review-pr/SKILL.md`. Related: [[assistant-judgement-not-scripted]], [[no-legacy-data-wiped-on-deploy]].

Nuance he added the same day: this is not a ban on guardrails. "En algún momento sí vamos a querer añadirle algún guardrail": a deliberate guardrail (something the Assistant could do and must not) is fine and is his decision; what is rejected is residue of a removed capability. He applied the same thinking to data: a `kind` column that can only hold `analysis` after reports were removed is "un síntoma de algo que alguna vez existió" and should not exist.
