# Epic 01 · Boards and brief

Feature: `playbook-studio-tabs` · Status: see `state.json`

## Goal

The boards of the studio and the briefs say what was decided on 2026-12-15: one version number, the list of the draft's changes, "3 more" open and what picking from it does. Later epics build against them.

## Why this is one testable unit

It is verified by opening files and running the artboard check. No server is involved.

## Start

No server is needed. Run in `/home/andres/Helios/titration/.claude/worktrees/playbook-studio-tabs`: `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first`.

Open: `docs/design/mockups/conversation-first/project/`. Ready when: the folder lists `Studio-More-Open.dc.html`.

## Scenarios

### S1 · One number on every board of the studio

- Given: the project folder
- When: the person opens `Studio-Tabs` and `Studio-Switch`
- Then: the version control reads "Version 1.0.0 · draft"; no board of the studio says "Version 3" or "Version 9"

### S2 · The new boards

- Given: the project folder
- When: the person opens `Studio-More-Open`, `Studio-More-Picked` and `Studio-Draft-Changes`
- Then: they see the list under "3 more", the picked analysis as the fourth tab, and the draft's changes above the published versions

### S3 · The briefs agree

- Given: `docs/design/modules/12-playbooks/brief.md` and `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- When: the person reads the Decision log and the version line
- Then: both say one number, and the Decision log has a row dated 2026-12-15

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-boards` | M | none | The generator, the boards of the studio corrected, three new boards |
| `02-briefs-and-pending` | S | `01-boards-and-brief/01-boards` | Module brief, feature briefs, registry |
