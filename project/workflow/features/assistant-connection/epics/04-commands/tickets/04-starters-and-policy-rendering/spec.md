# Ticket 04 · Starters and policy rendering

Feature: `assistant-connection` · Epic: `04-commands` · Size: M · Depends on: `04-commands/03-slash-menu`

## Read first

- `docs/design/modules/00-shell/brief.md` (Patterns: dashed border means proposed; Walkthrough point 8)
- Artboards `docs/design/mockups/shell/Assistant-Slash.dc.html` (starters in an empty conversation: title, note, rows), `Assistant-Tabs.dc.html` (the "Proposed in the page" line with the dashed border), `Assistant-Answered.dc.html` (a Does now turn: thought opened with the step, answer, sources)
- `docs/design/05-pending.md` rows 13 and 77
- `docs/decisions/0015-assistant-contract.md` (Events `command`, `proposal`; Turn `command`, `proposal`)
- `AGENTS.md` (rules 9, 10, 12)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (`AssistantStarters`, `AssistantStarter`), `packages/ui/src/components/proposal/proposal.tsx` (`Proposal`, `WaitingLine`)
- `apps/web/src/shell/AssistantConversation.tsx`, `AssistantAnswerView.tsx`, `apps/web/src/stores/assistant.ts`

## Requirement

An empty conversation offers what the Assistant can do here, and each policy looks like itself.

- **Starters.** A conversation with no turn shows `AssistantStarters` with the title `Ask about this page` (the artboard's "Ask about <item>" with the page as the item), the note `Answers stay here. Changes appear in the page as proposals you accept or reject.`, and one row per starter in the catalog for the page, in catalog order, showing the starter text. Clicking a row sends the turn with that text and `command {name}`. No starters in the catalog: the title and note only. Catalog unavailable: the title and note only.
- **Command line.** A turn with `command` shows its question as typed (it already starts with `/<name>`); no extra badge.
- **Proposes.** A turn with `proposal` renders, above the answer text, the library's `Proposal` with the dashed border, the heading `Proposed in the page`, the proposal's `title` and `summary`; no Accept or Reject (Analysis brings them, row 13); the answer text follows.
- **Does.** Nothing beyond what tickets 04 and 05 of epic 02 render: the thought with the step and its time, the answer, the sources line (row 77 records that this is the receipt for now).
- **Not allowed.** A turn whose failure code is `command_not_allowed` shows `Failed · this command is not available to you · Retry`; `command_not_found` shows `Failed · this command does not exist here · Retry` (ticket 04 of epic 02's mapping gains these two).

## Acceptance

1. Conversation tests with a mocked store: an empty conversation with a catalog of two starters renders the title, the note and the two rows; clicking the second calls `ask` with its text and `command {name: "do-sample"}`; no starters renders title and note only.
2. Turn tests: a turn with `proposal` renders `Proposed in the page`, the title and summary inside a dashed-border element, then the answer; a turn without `proposal` renders no such element; failures `command_not_allowed` and `command_not_found` render their lines.
3. `pnpm --filter @titration/web check` and `test` green; the ui skill's grep for hex colours finds nothing new.

## Constraints

- Library parts only; a gap is fixed in `packages/ui` (rule 10).
- Copy exactly as above; vocabulary rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Accept or Reject on a proposal; changes in the page; `@` context.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
