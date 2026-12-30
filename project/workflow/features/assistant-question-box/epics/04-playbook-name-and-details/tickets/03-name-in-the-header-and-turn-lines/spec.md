# Ticket 03 · The name in the header, rename by double click, and the lines of the turn

Feature: `assistant-question-box` · Epic: `04-playbook-name-and-details` · Size: M · Depends on: `04-playbook-name-and-details/01-name-origin-and-assumptions-stored`

## Read first

- `docs/modules/12-playbooks/playbook-auto-name-and-details/brief.md` (boards P7, P8; S1, S3), read with `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md` decisions 5, L10, L11, L12, which override it
- `AGENTS.md` (rules 1, 2, 3, 9, 10, 20, 21)
- `.agents/skills/ui/SKILL.md`
- `docs/design/mockups/conversation-first/project/Studio-First-Message.dc.html` (P7) and `conversation-first.css` (`.px-named`)
- `docs/modules/01-conversation/conversation-turn-summary/brief.md` (one list at the end of a turn)
- `apps/web/src/pages/conversation/PlaybookPanel.tsx` (232: no `onKeepName`), `AnalysisPanel.tsx` (how the analysis header renames by double click), `ArtifactPanelParts.tsx` (20: a label written for analyses only)
- `apps/web/src/shell/playbookLines.ts`, `TurnChangedList.tsx`, `savedVersionLines.ts`; `packages/ui/src/components/turn-summary/turn-summary.tsx` (`ChangedLine`, `ChangedName`, `ChangedLink`)
- `apps/web/src/pages/conversation/composer-placeholder.ts` (14: it does not know the open view)

## Requirement

Show, in the playbook studio, who named the playbook and what the Assistant wrote, and let the person rename in place.

- While the name is the Assistant's, the header shows beside it, smaller and grey, on the same line: "named by the Assistant · double click to rename". Once a person gave the name, those words are absent.
- Double click on the name lets the person type a new one, as the analysis header does; Enter keeps it, Escape leaves it. A rename that fails is told and the old name stays. Asking the Assistant to rename gives the same result, the name being then the person's.
- The list of what the turn changed, at the end of the Assistant's turn, has:
  - "Named this playbook **<name>**" in the turn where the Assistant gave or changed the name;
  - "Wrote what it is for, the questions it answers and the Guide, from what we built · Details" in a turn where it wrote any of them, "Details" being a link that opens the Details view;
  - "Renamed by you · the Assistant no longer changes the name" after a rename by the person, whether by double click (with no turn, placed as the lines of a button are) or by asking.
- With Details open the composer's placeholder reads "Say what to change in the playbook or its details".
- The lines survive a reload of the conversation.

## Acceptance

1. Given a playbook named by the Assistant, then the header shows the name and "named by the Assistant · double click to rename" on one line.
2. Given that header, when the person double clicks the name, types another and presses Enter, then the header shows the new name without those words, and the conversation shows "Renamed by you · the Assistant no longer changes the name".
3. Given the first turn of a new playbook, then its list of what changed has "Named this playbook" followed by the header's name, and "Wrote what it is for, the questions it answers and the Guide, from what we built · Details"; choosing "Details" opens the Details view.
4. Given Details open, then the placeholder reads "Say what to change in the playbook or its details"; with Analyses open it is the one of today.
5. Given a later turn that changes neither name nor details, then neither line appears in it.
6. After a reload the same lines are in the same turns.

## Constraints

- Details itself does not change: its fields, hints and notes are the ones built today; no "Written by the Assistant" mark, no Guide field, no count of assumptions.
- The copy above is drawn by the product and is exact. Components come from `@helios/ui`; a missing part (the words beside a name) is added there, with a story, never as custom markup in `apps/web`.
- Lines go in the turn's one list, never between paragraphs; a turn has at most one list.
- Rename in the header is the same behaviour and code path as for an analysis: one place (AGENTS.md rule 3).
- No test of colours, sizes or classes.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Source of the lines (orchestrator decision, 2026-12-17, after the implementer found no per-turn data): the Assistant service records them as facts of its own turn, from the results of its own playbook tool calls in that turn (`titration_write_playbook_about` gave a name it kept, wrote purpose/questions), stored with the turn record so they survive Publish and a reload; the web reads them with the turn, as it reads the action lines of buttons. Do not expose new per-turn fields from `services/titration` changes. "Renamed by you" (double click in the header) is a new kind of the existing conversation action (`conversation-action.ts`, `record-conversation-action`, `action-lines.ts`, the web contract), recorded like a button's action; `services/assistant` may take it.

## Out of scope

- "You chose Save as playbook" and its turn (ticket 04); Publish (epic 05).
- Storing who named it (ticket 01).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `test`, `pnpm --filter @titration/web check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
