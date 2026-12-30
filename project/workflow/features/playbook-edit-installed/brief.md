# Edit a playbook made here

Slug: `playbook-edit-installed` · Created: 2026-12-16 · Branch: `feat/playbook-edit-installed` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/playbook-edit-installed`

## Request

`/analyze playbook-edit-installed`: the feature brief `docs/modules/12-playbooks/playbook-edit-installed/brief.md`.

## Understanding

A playbook the Organization made can be changed from the Playbooks page: a pencil opens the studio on it, always, also when the conversation it was made in was deleted. People keep the published version until the next Publish. The detail says how many analyses the team saved from it, and an analysis is tied to its playbook by id, so a new name never breaks or splits anything.

## Before executing

Nothing to wait for: #644 (`playbook-install-obvious`) was merged on 2026-12-16 and is in the branch.

## Scope

In:
- The pencil and the bin in the head of the detail
- Edit opens the studio, with a new conversation when the original was deleted
- Deleting a conversation leaves a published playbook whole
- The playbook of an analysis and of a report by id, with the name it has now everywhere
- The line with the count of saved analyses and the link to the Library

Out:
- Who made a playbook: no longer shown (2026-12-16, #651), so no person is stored
- Redrawing P29: #651
- The history of the conversations of a playbook: an idea, #652
- Make a copy to edit and the note of a Helios playbook: `playbook-copy-native`
- About and Preview: `playbook-preview`
- Landing on one group of the Library: the link opens the Library

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What the pencil does when the conversation the playbook was made in was deleted | The studio opens all the same, with a new, empty conversation | A published playbook must always be editable |
| 2 | What the detail counts after the playbook is renamed | The same analyses: the tie is the playbook's id and the name is always read from the playbook | The owner: tying by title is a broken reference |

## Settled by logic

1. A playbook made here that is not installed has the pencil too, beside what that state shows today.
2. The bin removes at once and asks nothing, as today. Helios playbooks get the same bin, and no pencil.
3. No saved analysis: no line.
4. One: "Your team saved 1 analysis that started from this playbook. See it in the Library".
5. The link opens the Library, by playbook, as it opens today.
6. The playbook's name in the header of a saved analysis links to that playbook, no longer to the page Playbooks.
7. Two saved analyses of one playbook never share a title: "one playbook" is now its id.
8. The name recorded with an analysis is shown only when the playbook is no longer in the product (Helios retired it).
9. The line of the first version, "Made from the playbook <name>", follows the name too.
10. The head line is "v1.0.0 · <topic>", as #644 builds it; the words "Installed" and "Installed just now" stay as #644 leaves them.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `apps/web` | The detail of a playbook, the Library, the header of a saved analysis | `docs/modules/12-playbooks/playbook-edit-installed/brief.md`, `.agents/skills/ui/SKILL.md` |
| `services/titration` | Origin by id, the count, the draft's conversation, what a deleted conversation takes | `services/titration/README.md`, `.agents/skills/backend/SKILL.md`, ADR 0038 and 0043 |
| `services/mcp` | Descriptions that say the origin is the playbook's name | `services/mcp/README.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-edit-and-remove` | The pencil and the bin | 1 |
| `02-edit-always-opens` | The studio opens with a new conversation when the original was deleted | 3 |
| `03-origin-by-id` | A renamed playbook keeps its analyses | 2 |
| `04-saved-by-the-team` | The count and the link to the Library | 1 |

## Design gaps recorded

Rows 354 and 355 of `docs/design/05-pending.md`. The tickets also update rows 304, 335 and 348.

## Open questions

None.
