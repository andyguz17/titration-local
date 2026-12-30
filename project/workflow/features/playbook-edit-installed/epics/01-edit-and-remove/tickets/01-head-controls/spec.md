# Ticket 01 · The pencil and the bin

Feature: `playbook-edit-installed` · Epic: `01-edit-and-remove` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-edit-installed/brief.md`, "Decisions of 2026-12-16" first
- Board P29, `docs/design/mockups/conversation-first/project/Playbooks-Made-Here-Edit.dc.html` (who made the playbook is no longer shown)
- `.agents/skills/ui/SKILL.md` (icon buttons); `docs/modules/00-shell/ui-standard-buttons/brief.md` if present
- `apps/web/src/pages/playbooks/PlaybookDetail.tsx` (`OpenInStudio`, `Action`), `apps/web/src/pages/conversation/PlaybookDiscard.tsx` (`DiscardBin`, the button to follow), `apps/web/src/shell/useOpenPlaybook.ts`
- Test: `apps/web/src/shell/PlaybooksInstall.test.tsx`; `apps/web/README.md` ("Open in the studio")

Paths and names were read on `origin/main` on 2026-12-16, before #644 was merged; where #644 moved something, follow what is there now.

## Requirement

At the right end of the head of the detail, on the line of the name:

- A playbook made here, installed or not: a square icon button with a pencil, tooltip and name "Edit this playbook". It opens the studio on that playbook, at the address "Open in the studio" opened; Close in the studio returns where it returned before.
- Every installed playbook, made here or by Helios: after the pencil when there is one, a square icon button with a bin, tooltip and name "Remove". It does what the text button did: removes at once, asks nothing, and is off while removing.

The text buttons "Open in the studio" and "Remove" are gone. Everything else of the head stays as it is: the line "v1.0.0 · <topic>", "Installed", "Installed just now", what is missing.

## Acceptance

Observable statements; the validator checks them from the outside.

1. An installed playbook made here shows "Edit this playbook", then "Remove", both icons with no text.
2. The pencil opens the studio on the same playbook; no new playbook appears.
3. A playbook made here that is not installed shows the pencil and no bin.
4. An installed Helios playbook shows the bin and no pencil.
5. A change not published leaves the installed version as it was.

## Constraints

- The outline icon button of 32 px that the studio's header uses. No custom CSS.
- Update row 304 of `docs/design/05-pending.md`: Edit on a playbook made here that is not installed is built (row 354).
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Make a copy to edit and the note of a Helios playbook (`playbook-copy-native`).
- A question before removing.
- What the pencil does when the conversation was deleted (`02-edit-always-opens/03-edit-opens-a-new-conversation`).

## Definition of done

- Tests guard the new rules; none pins looks or copy alone. Tests that pinned the old behaviour are changed or removed here and listed in the report with the reason.
- `pnpm --filter @helios/ui check`, `test`, `build` (when `packages/ui` changed) and `pnpm --filter @titration/web check`, `test` are green.
- READMEs and doc comments that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
