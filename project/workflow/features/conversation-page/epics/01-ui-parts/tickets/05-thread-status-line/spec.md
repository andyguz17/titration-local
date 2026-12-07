# Ticket 05 · The status line of a thread

Feature: `conversation-page` · Epic: `01-ui-parts` · Size: S · Depends on: none

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Scope": status lines drawn differently from answers; "Components from `@helios/ui`")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/01-ui-parts/epic.md` (S4, "Notes for the tickets")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/decisions/0012-helios-ui-component-library.md` (inferred states)
- `docs/design/modules/01-conversation/brief.md`, "Patterns fixed here" (status lines are not answers)
- Artboard `docs/design/mockups/conversation-first/project/Artifact-Saved.dc.html` (a `.cv-sys` line in a thread) and `conversation-first.css` (`.cv-sys`, `.cv-sys .icon`)
- `packages/ui/src/components/assistant-panel/turn-status.tsx` (`TurnStatus`, the stopped or failed line, which is a different part and stays), `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (`AssistantAnswer`), `packages/ui/src/icons/` (`CheckIcon`), `packages/ui/src/index.ts`, `packages/ui/README.md` ("Assistant parts")

## Requirement

`@helios/ui` gains the status line of a thread, `ThreadStatus`, in `packages/ui/src/components/thread-status/`: the line `cv-sys` of the artboards. It shows the text it is given in small muted type with a check before it, so a person tells it apart from an answer at a glance. The check is decoration; the text is the consumer's.

## Acceptance

1. `ThreadStatus` is exported from `@helios/ui`.
2. Storybook has the story "Assistant/ThreadStatus › Default" (`Default`): one line reading "Saved to the Library as version 1" with a check before the text.
3. Storybook has the story "Assistant/ThreadStatus › After an answer" (`AfterAnAnswer`): an answer drawn with `AssistantAnswer` followed by the status line; the line is smaller and more muted than the answer's text.
4. The line shows exactly the text it is given, and the check is hidden from assistive technology. A unit test named `ThreadStatus > shows the text it is given and hides the check from assistive technology` covers it.
5. Both stories render in light and dark; no file under `packages/ui/src/components/thread-status/` contains a hex colour.
6. `packages/ui/README.md` ("Assistant parts") and the component table of `.agents/skills/ui/SKILL.md` name `ThreadStatus`.
7. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` exit 0.

## Constraints

- Library conventions: `thread-status.tsx`, `thread-status.stories.tsx`, `thread-status.test.tsx` in the folder; a `data-slot` on the root; export from `packages/ui/src/index.ts`.
- The story text is exactly "Saved to the Library as version 1" (the design brief's example). The component holds no text of its own.
- It is not an answer and not a `TurnStatus`: it has no Retry, no danger tone and no other kind. `TurnStatus` keeps its stopped, failed and not-sent lines unchanged.
- Colours only from the theme contract (muted text, the theme's success colour for the check); no hex. The `cv-*` stylesheet is the visual reference; there is no design-system `preview.html` for this part, so no fidelity fixture is required; say so in the report.
- Rule 20: one test for what the line says and what assistive technology hears; no test of classes or sizes.
- Rule 9: the Assistant, a Conversation, a Plan; never "chat". Rule 10: only what the artboards draw; anything else is tagged `inferred` (ADR 0012).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Showing a status line in the thread of the conversation page (`03-start-and-conversation-page/04-conversation-page`).
- Saving to the Library and the artifact row (`analysis-artifact`, module 02).
- The stopped or failed status with Retry (`TurnStatus`, existing). Any change in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and says that no fidelity fixture applies.
