# Ticket 02 · The Start composer and the starter tiles

Feature: `conversation-page` · Epic: `01-ui-parts` · Size: M · Depends on: none

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Behaviour", Start; "Components from `@helios/ui`")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Scope", decisions 3 and 4, the table of starter sentences) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/01-ui-parts/epic.md` (S2, "Notes for the tickets")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/decisions/0012-helios-ui-component-library.md` (inferred states)
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" points 1 and 2, "Patterns fixed here" (the composer)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Main-Empty.dc.html` (the composer and the tiles of Start) and `conversation-first.css` (`.cv-composer`, `.cv-composer__input`, `.cv-composer__tools`, `.cv-tool`, `.cv-composer__data`, `.cv-send`, `.cv-tiles`, `.cv-tile`, `.cv-tile__ic`, `.cv-tile__t`, `.cv-tile__d`; where a class is defined more than once the last rule counts)
- `packages/ui/src/components/composer/` (`composer.tsx`, `composer.stories.tsx`, `composer.test.tsx`): the parts the Start composer is made of
- `packages/ui/src/components/slash-menu/starters.tsx` and `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (the starters of the dock, whose names are taken), `packages/ui/src/icons/`, `packages/ui/src/index.ts`, `packages/ui/README.md` ("Assistant parts")

## Requirement

`@helios/ui` gains the two parts of Start that `Main-Empty.dc.html` draws under the greeting.

The Start composer, `StartComposer`, in `packages/ui/src/components/start-composer/`: the roomy box where the person writes their first message. It is made of the existing `Composer` parts, so writing, Enter, Shift+Enter, Send and a menu the host opens over it behave exactly as in `Composer`. Under the draft, one row holds, in this order: Attach, the playbooks button, a quiet note, and Send at the end. The consumer gives the placeholder, the label of the playbooks button, the text of the note, and says whether Attach and the playbooks button are disabled. With no note the row shows the two buttons and Send and nothing in between.

The starter tiles, `StarterTiles` with `StarterTile`, in `packages/ui/src/components/starter-tiles/`: a group named by the consumer ("Ways to start" on Start) of tiles, each a button with an icon in a series colour and a title. The subtitle is the tile's accessible description and is not shown, which is how the artboard renders (the last `.cv-tile__d` rule of the stylesheet hides it). Picking a tile calls back with that tile. The tiles sit four in a row and two in a row at narrow widths, as `.cv-tiles` does.

## Acceptance

1. `StartComposer`, `StarterTiles` and `StarterTile` are exported from `@helios/ui`.
2. Storybook has the story "Assistant/StartComposer › Default" (`Default`): the input is named "Message to the Assistant" and shows the placeholder "Ask about your lab, or say what you want to make"; under it, in order, a disabled button "Attach", a disabled button "No playbooks", the note "Data as of 2026-10-06 04:12" and the button "Send".
3. Storybook has the story "Assistant/StartComposer › No data date" (`NoDataDate`), tagged `inferred`: the same composer with no note.
4. Enter and Send both send the draft and clear it; a blank draft is never sent; Shift+Enter starts a new line. A unit test named `StartComposer > sends the draft on Enter and from Send and never a blank one` covers it.
5. A host that takes Enter in the input (the slash menu does) keeps the draft from being sent. A unit test named `StartComposer > lets a menu of the host take Enter` covers it.
6. Storybook has the story "Assistant/StarterTiles › Default" (`Default`): a group named "Ways to start" with four buttons in this order, each showing an icon and its title, and carrying its subtitle as accessible description: "Analyse something" / "Get the numbers behind a question", "Write a report" / "Turn results into a document to share", "Follow up on a finding" / "Give someone a task and track it", "See our data" / "What we receive and how fresh it is". The four icons take the first four series colours of the theme, in order. Pressing a tile reports the pick in the Actions panel.
7. Picking a tile calls back once with the tile that was picked. A unit test named `StarterTiles > reports the tile that was picked` covers it.
8. All three stories render in light and dark with the theme's colours; no file under `packages/ui/src/components/start-composer/` or `packages/ui/src/components/starter-tiles/` contains a hex colour.
9. `packages/ui/README.md` ("Assistant parts") and the component table of `.agents/skills/ui/SKILL.md` name `StartComposer` and `StarterTiles`.
10. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` exit 0.

## Constraints

- Library conventions: a folder per component, each with its component file, stories and tests (`start-composer.tsx`, `start-composer.stories.tsx`, `start-composer.test.tsx`; `starter-tiles.tsx`, `starter-tiles.stories.tsx`, `starter-tiles.test.tsx`); `data-slot` on the parts; export from `packages/ui/src/index.ts`.
- The Start composer goes through the existing `Composer` parts (the epic's words): no second draft state, no second Enter handling, no copy of `ComposerInput`. `Composer` and its stories and tests keep working unchanged for their other consumers (rule 2: list in the report what was checked).
- Copy exactly as quoted above; it comes from `Main-Empty.dc.html`. The note and the label of the playbooks button are the consumer's text: the component does not format a date and does not know what a playbook is.
- The names `Starters`, `StarterItem`, `AssistantStarters` and `AssistantStarter` belong to the dock's starters and stay as they are; this ticket neither renames nor removes them.
- Icons come from `@helios/ui/icons`; the tile takes its icon from the consumer. An icon the artboard draws and the set lacks is added through the set's own procedure (`pnpm --filter @helios/ui icons`), not drawn inline.
- Colours only from the theme contract (the series colours are the theme's chart colours); no hex. Focus rings from the tokens; every button reachable with the keyboard.
- The tile shows its icon and title only, as the artboard renders. The subtitle is kept as the tile's accessible description (`aria-describedby` or the equivalent of the library), never as visible text.
- No design-system `preview.html` exists for these parts, so no fidelity fixture is required; say so in the report.
- Rule 20: the tests guard the composer's sending rules and the tile's callback, not markup or copy.
- Rule 9: the Assistant, a Conversation, a Plan; never "chat". Rule 10: only what the artboard draws; anything else is tagged `inferred` (ADR 0012).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Start page, its greeting, where the note's date comes from, the starters of the catalog and what a starter sends (`03-start-and-conversation-page/03-start-page`, `02-assistant-in-a-conversation/02-start-starters`). Any change in `apps/web`.
- Making Attach work (`conversation-documents`) or the playbooks button (`conversation-playbook-questions`).
- The slash menu itself (`SlashMenu` exists; the page mounts it).
- The small composer at the foot of a conversation (`03-start-and-conversation-page/04-conversation-page`).
- The "No playbooks yet" section of Start (`03-start-and-conversation-page/03-start-page`).
- Removing the dock's starters (`05-retire-dock-ask-palette-home/04-remove-dock-parts-from-ui`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and says that no fidelity fixture applies.
