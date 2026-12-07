# Ticket 06 · A message that waits

Feature: `conversation-page` · Epic: `01-ui-parts` · Size: S · Depends on: none

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Scope": another message can be written while the Assistant works)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` (decision 5; "Settled by logic", The queue) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/01-ui-parts/epic.md` (S4, "Notes for the tickets")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/decisions/0012-helios-ui-component-library.md` (inferred states)
- `docs/design/modules/01-conversation/brief.md`, "Patterns fixed here" (while it works the composer shows Stop and accepts another message)
- `docs/design/05-pending.md`, row 241 (the waiting message is built before it is drawn)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Quick-Fact.dc.html` and `Artifact-Making.dc.html` (what a person said, `.cv-said`) and `conversation-first.css` (`.cv-said`, `.cv-pill-btn`; where a class is defined more than once the last rule counts)
- `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (`AssistantQuestion`), `packages/ui/src/components/button/`, `packages/ui/src/icons/` (`XIcon`), `packages/ui/src/index.ts`, `packages/ui/README.md` ("Assistant parts")

## Requirement

`@helios/ui` gains a message that waits, `QueuedMessage`, in `packages/ui/src/components/queued-message/`: a message the person sent while the Assistant was working and that has not left yet. It shows the person's text the way the artboards draw what a person said (the bubble of `.cv-said`), the word "Waiting", a button "Send now" and a control to remove the message. "Send now" and the remove control each call back to the consumer; the component keeps no queue and sends nothing itself.

## Acceptance

1. `QueuedMessage` is exported from `@helios/ui`.
2. Storybook has the story "Assistant/QueuedMessage › Default" (`Default`), tagged `inferred`: the text "only for women", the word "Waiting", a button "Send now" and a button whose accessible name is "Remove". Pressing each reports it in the Actions panel.
3. Storybook has the story "Assistant/QueuedMessage › Two waiting" (`TwoWaiting`), tagged `inferred`: two waiting messages one under the other, "only for women" then "and by age", each with its own "Waiting", "Send now" and "Remove".
4. Pressing "Send now" calls back once to send the message and does not ask to remove it. A unit test named `QueuedMessage > asks to send it now` covers it.
5. Pressing the remove control calls back once to remove the message and does not ask to send it. A unit test named `QueuedMessage > asks to remove it` covers it.
6. Both controls are buttons reachable with the keyboard, with the focus ring. Both stories render in light and dark; no file under `packages/ui/src/components/queued-message/` contains a hex colour.
7. `packages/ui/README.md` ("Assistant parts") and the component table of `.agents/skills/ui/SKILL.md` name `QueuedMessage`.
8. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` exit 0.

## Constraints

- Library conventions: `queued-message.tsx`, `queued-message.stories.tsx`, `queued-message.test.tsx` in the folder; `data-slot` on the parts; export from `packages/ui/src/index.ts`.
- Copy exactly: "Waiting" and "Send now" (brief, decision 5). The remove control shows the library's close icon and is named "Remove" for assistive technology.
- The waiting message is not drawn on any artboard (pending row 241): every story of this part carries the `inferred` tag, and nothing beyond the text, "Waiting", "Send now" and remove is added (no count, no position, no time).
- The person's text is shown as written, as plain text; it is never parsed as Markdown.
- Colours only from the theme contract; no hex. No design-system `preview.html` exists for this part, so no fidelity fixture is required; say so in the report.
- Rule 20: the tests guard the two callbacks, not markup or copy.
- Rule 9: the Assistant, a Conversation, a Plan; never "chat". Rule 10: the decision to build this before it is drawn is the owner's (row 241); do not extend it.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The queue itself, its order, what "Send now" stops and when a waiting message leaves by itself (`04-the-whole-answer/03-queue-and-send-now`).
- How a sent question is drawn in the thread (`03-start-and-conversation-page/04-conversation-page`).
- Stop in the composer (`ComposerStop`, existing). Any change in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and says that no fidelity fixture applies.
