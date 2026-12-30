# Ticket 05 · Open in the studio, on Playbooks

Feature: `playbook-versions-and-fixes` · Epic: `05-playbook-versions` · Size: S · Depends on: `05-playbook-versions/04-studio-selector`

## Read first

- `AGENTS.md` (rules 2, 9, 20) and `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (request line "A published playbook cannot be entered again"; "What was found", Playbooks page)
- Board C1: `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/proposal/project/Playbooks-Open.dc.html` and its folded board in `docs/design/mockups/conversation-first/project/`
- `../02-publish-again-and-choose/spec.md`, "Playbooks names the conversation": `GET /playbooks/{id}` answers `conversationId` and `draftId`, both null for a playbook Helios ships
- `apps/web/src/pages/playbooks/PlaybookDetail.tsx` (`Action`), `PlaybooksPage.tsx`, `apps/web/src/stores/playbooks.ts`, `apps/web/src/services/playbooks` (the `Playbook` type and its guard), `apps/web/src/shell/useOpenPlaybook.ts` (`openPlaybookPath`), `InAppLink.tsx`

## Requirement

On Playbooks, the detail of a playbook this Organization made shows "Open in the studio". Pressing it goes to `openPlaybookPath(conversationId, draftId)`: its conversation, with the studio open on the right as ticket 04 leaves it (the selector, the pieces, About, Source), where it can be changed and published again.

- The action shows when the detail's `conversationId` and `draftId` are both there, whatever the playbook's state. Installed, as board C1 draws it: the word "Installed" with its check, then "Open in the studio" as the primary button, then "Remove". Not installed: "Open in the studio" as an outline button beside "Install", which stays the primary one.
- "Installed just now" still replaces "Installed" right after an install, as today.
- A playbook Helios ships has neither field and shows no such action: its detail is exactly as today.
- The web type of a playbook's detail and its guard take the two fields as optional or null; the list rows are unchanged.

Add to the pending row ticket 04 wrote in `docs/design/05-pending.md` (or one row of its own if that is clearer): "Open in the studio" on a playbook made here that is not installed is not drawn, and a playbook whose conversation was deleted opens what any missing conversation shows.

## Acceptance

1. The detail of an installed playbook made here shows "Installed", a button "Open in the studio" and "Remove", in that order.
2. Pressing it changes the address to `/conversations/{conversationId}?playbook={draftId}` and the studio shows the playbook's name and its selector.
3. After "Remove", the same detail shows "Install" and "Open in the studio".
4. The detail of a playbook Helios ships (for example "Lab Reports by Status") has no "Open in the studio".

## Constraints

- One action in one place: the button is in the detail's head only, never in a list row and never in a menu.
- It is navigation inside the app (`InAppLink` or the router), not a new tab.
- Rule 20: a test is worth it for the one rule here, "only a playbook this Organization made offers it"; name it "offers Open in the studio only for a playbook made here".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Drafts in the list (they already open their conversation), deleting a playbook, "Update available".
- Any change in titration: the two fields come from ticket 02.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
