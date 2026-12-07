# Ticket 03 · The frame of the panel on the right

Feature: `conversation-documents` · Epic: `01-ui-parts` · Size: M · Depends on: none

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` ("Scope", "Behaviour", "Components from `@helios/ui`", "Planning notes")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md` (decisions 2, 2b, 2c, 6) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/01-ui-parts/epic.md` (S3, "Notes for the tickets": the library conventions and `03-panel-frame`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `packages/ui/README.md` ("Assistant parts", "Work on it")
- `docs/decisions/0012-helios-ui-component-library.md` (inferred states)
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" point 6 with its paragraphs "The document on the right", "One thing on the right at a time" and "The document in its other states"
- Artboards in `docs/design/mockups/conversation-first/project/`: `Attach-Open.dc.html` (C9, the head on page 1, Previous disabled), `Attach-Cited.dc.html` (C10, "Page 4 of 12"), `Document-Loading.dc.html` (C15), `Document-Image.dc.html` (C16) and `Document-Text.dc.html` (C17) (a head with Close only), `Document-Scan.dc.html` (C18, the quiet line under the head), `Document-Error.dc.html` (C19), and `Artifact-Open.dc.html` (the same frame holding an analysis: what the controls place must be able to take later)
- CSS reference `docs/design/mockups/conversation-first/project/conversation-first.css`: `.cv-artf`, `.cv-artf__head`, `.cv-artf__t` and `.cv-artf__t span`, `.cv-round` and `.cv-round[disabled]`, `.cv-piece__ic`, `.cv-dv__pg`, `.cv-dv__note` (where a class is defined more than once the last rule counts)
- `packages/ui/src/components/split/` (`split.tsx`, `split.stories.tsx`, `split.test.tsx`): `Split`, `SplitConversation`, `SplitConversationBody`, `SplitConversationFoot`, `SplitArtifact`
- `packages/ui/src/components/icon-button/`, `packages/ui/src/icons/` (`ChevronLeftIcon`, `ChevronRightIcon`, `FileIcon`), `packages/ui/src/index.ts`

## Requirement

`@helios/ui` gains the frame of whatever opens on the right of a conversation, `ArtifactPanel`, in `packages/ui/src/components/artifact-panel/`. A document uses it in this feature; an analysis and a report use it later. It goes inside `SplitArtifact`.

The frame is a head and a body:

- `ArtifactPanel`: the frame. It fills the height it is given; the head stays and the body scrolls on its own.
- `ArtifactPanelHead`: holds, in this order, a place for an icon, the title (a heading, cut with an ellipsis when it does not fit), one muted subtitle under the title, a place for controls, and Close. Close is a control named "Close" that calls back; it is always the last control of the head.
- `ArtifactPanelBody`: the part that scrolls.
- `ArtifactPanelPages`: the page stepping that goes in the controls place. It shows a control named "Previous page", the text "Page 4 of 12" (from the page and the number of pages it is given) and a control named "Next page". Previous page is disabled on the first page and Next page on the last. Pressing one calls back with the page to go to; the part keeps no page of its own.
- `ArtifactPanelNote`: one quiet line under the head, above the body, with the caller's text ("This page is a scan, so the passage cannot be highlighted.").

The controls place is empty for a document that has no pages (an image, a text, a document loading or not shown): the head then shows the icon, the title, the subtitle and Close. `analysis-artifact` will put Visual, Source, Save to Library and More there; this ticket does not build them.

`Split`, `SplitConversation` and `SplitArtifact` keep their behaviour.

## Acceptance

1. `ArtifactPanel`, `ArtifactPanelHead`, `ArtifactPanelBody`, `ArtifactPanelPages` and `ArtifactPanelNote` are exported from `@helios/ui`.
2. Storybook has, under "Patterns/ArtifactPanel", the stories:
   - `Document`: an icon, the title "Discharge policy 2026.pdf", the subtitle "PDF · 12 pages · attached to this conversation", "Previous page", "Page 4 of 12", "Next page" and Close. Pressing Close, Previous page or Next page reports it in the Actions panel.
   - `FirstPage`: the same head with "Page 1 of 12" and Previous page disabled.
   - `LastPage`: the same head with "Page 12 of 12" and Next page disabled; tagged `inferred`.
   - `NoPages`: the title "Ward board.png", the subtitle "Image · 1.2 MB · attached to this conversation" and Close, with nothing in the controls place.
   - `WithNote`: the title "Discharge policy 2019, scanned.pdf", the subtitle "PDF · 9 pages · attached to this conversation", "Page 3 of 9" and, under the head, "This page is a scan, so the passage cannot be highlighted."
3. Storybook has, under "Patterns/Split", the story `WithPanel`: the split with the conversation column and an `ArtifactPanel` inside `SplitArtifact`, its body long enough to scroll.
4. Close is named "Close" and calls back once. A unit test named `ArtifactPanel > reports Close from the control named Close` covers it.
5. Previous page and Next page call back with the page before and the page after. A unit test named `ArtifactPanel > steps to the previous and to the next page` covers it.
6. Previous page is disabled on the first page and Next page on the last, and a disabled one does not call back. A unit test named `ArtifactPanel > disables Previous page on the first page and Next page on the last` covers it.
7. The body scrolls and the head does not. A unit test named `ArtifactPanel > scrolls the body and never the head` covers it.
8. The existing tests of `Split` still pass.
9. All the stories render in light and dark with the theme's colours; no file under `packages/ui/src/components/artifact-panel/` contains a hex colour.
10. `packages/ui/README.md` and the component table of `.agents/skills/ui/SKILL.md` name `ArtifactPanel`.
11. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` exit 0.

## Constraints

- Library conventions: `artifact-panel.tsx`, `artifact-panel.stories.tsx`, `artifact-panel.test.tsx` in the folder; `data-slot` on the parts; export from `packages/ui/src/index.ts`.
- The panel is a region with an accessible name the caller gives ("Document" on the artboards). The title is a heading. Every control is reachable with the keyboard, in the order drawn, with the focus ring of the tokens.
- Copy is literal: "Close", "Previous page", "Next page", "Page 4 of 12". The title, the subtitle and the note are the caller's text. Sentence case. Rule 9: never "chat".
- Colours only from the theme contract; no hex. A disabled control looks as `.cv-round[disabled]` draws it.
- One thing is open on the right at a time (decision 2c): the frame has no tabs and no place for a second title.
- No zoom, no search and no download control (pending row 258).
- `Split`, `SplitConversation`, `SplitConversationBody`, `SplitConversationFoot` and `SplitArtifact` keep their names, props and behaviour (rule 2: list in the report what was checked, `apps/web` included).
- Rule 10: `LastPage` is not drawn and is tagged `inferred` (ADR 0012); the other stories are drawn (C9, C10, C16, C18).
- Rule 20: the tests guard the rules above (Close, stepping, the disabled ends, what scrolls), not markup.
- No design-system `preview.html` exists for this part, so no fidelity fixture is required; say so in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- What goes in the body: the view of a document (`01-ui-parts/04-pdf-view`, `01-ui-parts/05-document-views`).
- The controls of an analysis or a report in the head, the runs line and the filters bar of `Artifact-Open.dc.html` (`analysis-artifact`, `report-artifact`).
- Opening and closing the panel, remembering what was open before, the address of the page (`04-document-on-the-right/01-open-and-close`). Any change in `apps/web`.
- Several things open at once (pending row 257, issue #412).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched, what was checked for `Split`, and says that no fidelity fixture applies.
