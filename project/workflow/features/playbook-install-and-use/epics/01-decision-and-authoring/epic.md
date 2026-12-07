# Epic 01 · The decision is recorded and a playbook can be written

Feature: `playbook-install-and-use` · Status: see `state.json`

## Goal

After this epic the repository says what a playbook is: one decision record with the council's verdict and the owner's decisions, a README in the folder where native playbooks live, a skill an agent follows step by step to add a native playbook, and a complete skeleton playbook to copy. No playbook ships and no code changes.

## Why this is one testable unit

Everything this epic produces is a document or a skeleton file. A person without code knowledge verifies it by opening five places in the repository and reading them: the decision record and its row in the index, the README of the playbooks folder, the skill, the template folder, and the two lists of skills. Nothing has to run.

## Start

No server is needed. Open the worktree `/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use` in a file browser or an editor.

Open: `docs/decisions/README.md`. Ready when: the file opens.

## Scenarios

### S1 · The decision record

- Given: the worktree at the head of `feat/playbook-install-and-use`
- When: the person opens `docs/decisions/README.md` and follows the row whose file name ends in `-playbooks-as-files-in-titration.md`
- Then: the record opens with `**Status:** Proposed` and `**Date:** 2026-11-26`, has the four sections Context, Decision, Alternatives considered and Consequences, says the released catalog holds no playbook, says Install is refused until every requirement is met, says the views are made at Install, and holds one table with the columns `Native` and `Organization-made` and five rows (where it lives, who sees it, how it is made, how it changes, what a deploy does to it)

### S2 · The record is tied to the earlier ones

- Given: the same record
- When: the person searches it for `0020`, `0035`, `0037`, `#463` and `3014`
- Then: each is found; the record says it amends ADR 0020 (installed playbooks are named in the turn context and the system prompt stays identical), and `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`, `0035-analysis-as-a-page-written-by-the-assistant.md` and `0037-views-made-by-the-assistant.md` each carry a line dated 2026-11-26 that links the new record

### S3 · The folder and the skill

- Given: the worktree
- When: the person opens `services/titration/playbooks/README.md`, then `.agents/skills/playbook-authoring/SKILL.md`
- Then: the README says the folder holds native playbooks, that samples live in `services/titration/playbooks-samples/` and never ship, and that a change to a playbook's content needs a version bump; the skill starts with a frontmatter whose `name` is `playbook-authoring`, is a numbered procedure, and says a playbook is never shipped without requirements

### S4 · The template is a whole playbook

- Given: the worktree
- When: the person lists `.agents/skills/playbook-authoring/template/`
- Then: it holds exactly `playbook.json`, `guide.md`, `working-notes.md`, `requirements.json`, `analyses/example-analysis/page.jsx`, `analyses/example-analysis/calculations.json`, `analyses/example-analysis/calculations/example_count.sql` and `views/your_playbook_id_example.json`; and the skill `playbook-authoring` has a row in `.agents/skills/README.md` and in the Skills table of `AGENTS.md`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-adr` | S | none | The decision record: council verdict, owner's decisions 1, 3 to 8, native against Organization-made, the amendments to ADR 0020, 0035 and 0037 |
| `02-format-template-and-skill` | M | `01-decision-and-authoring/01-adr` | The playbooks folder README, the `playbook-authoring` skill, the template playbook, and the skill listed in both lists |
