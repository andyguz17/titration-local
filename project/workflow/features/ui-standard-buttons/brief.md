# One button for the whole product

Slug: `ui-standard-buttons` · Created: 2026-12-15 · Branch: `feat/ui-standard-buttons` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/ui-standard-buttons`

## Request

`/analyze UI-standard-buttons`: the feature brief `docs/modules/00-shell/ui-standard-buttons/brief.md` (Ready in `ROADMAP.md`, card taken on the board on 2026-12-15).

## Understanding

Every button of the product becomes the same button: 4 px corners, flat, no shadow, at one of the heights the boards draw. Icon buttons are squares, the main action of a place is filled with the accent, and what floats over the page (menus, the bar over a selection, tooltips, dialogs) is set apart by a hairline instead of a shadow. The other controls the standard names (the composer, fields, tags, the menu, the rail) take the same corner. Nothing changes in what a button does.

## Scope

In:
- The corner and shadow tokens, in the design system files, the library theme and the web theme
- `Button` with the sizes the boards draw and no other; every use moved to them
- Every control of `@helios/ui` that sets a corner or a shadow by hand
- Every floating piece: flat, hairline, 4 px
- The pages of `apps/web` that draw a button by hand or force a button's geometry
- Storybook, a guard test in the library, the `ui` skill and the pending rows

Out:
- Any fill or background of a surface, the page of a report, the card corner: `ui-two-tone-surfaces` (draft pull request 592 by another person; this feature changes corners and shadows only, never a fill)
- The person's bubble, the "You chose" line, the picture sent, the rows of answers of a question, the folder tabs: their own features
- New buttons, new actions, new copy
- A drawing of the dark theme (pending row 211): the dark theme gets the same corner and shadow through the tokens

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which sizes does the one button have? | Only the ones the boards draw. Text: 30 px (default), 28 px (tight group), 26 px (row of a list). Icon: 32 px with a border, 28 px and 24 px without. The text sizes of 24 and 34 px and the icon sizes of 30, 26 and 34 px are removed; icon 30 becomes 28, icon 26 becomes 24, icon 34 becomes 32, text 24 becomes 26, text 34 becomes 30. Send (34 px) and the small close inside a tag belong to their place | Product owner, 2026-12-15 (option A): "one height per size" holds only with one table |
| 2 | The avatar in the top bar | Stays round; the one circle of the product | Product owner, 2026-12-15 |
| 3 | The segmented control (Visual and Source, All and Installed), the mode switch | 4 px corners at their own height | Settled by logic: the acceptance says no shape has a corner over 4 px |
| 4 | Tooltips and dialogs | Flat, 1 px hairline border, 4 px corners, no shadow | Settled by logic: decision 26; pending row 334 for the drawing |
| 5 | Pressed, focus, busy | The existing ones of `Button` stay | The feature brief says so |
| 6 | The danger and link variants | Stay; they take the corner and lose the shadow | Existing functionality that no board draws stays |
| 7 | Dark theme | Same corner and shadow through the tokens; nothing else | Pending row 211 stays open |
| 8 | Pages with no board in this canvas (Sources, Transforms, Admin, CDS Hooks, Monitoring) | They get the standard through the component; a forced geometry on a button is removed | "Every screen" reaches them by the component |
| 9 | Controls that are not buttons (composer, search field, text field, tag, number tile, checkbox) | Stay in this feature | No other feature holds them |
| 10 | The design system files (tokens, `bundle.css`, the Button and IconButton folders, `01-design-system.md`) | Updated here | The library's pixel check compares against them; closes the button part of pending row 312 |
| 11 | Working beside `ui-two-tone-surfaces` | In parallel; `origin/main` is merged before validating | The two share the tokens file; this one never touches a fill |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | `Button`, the theme, every control and floating piece with a hand-set corner or shadow, stories, fixtures, the guard test | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `docs/decisions/0012-helios-ui-component-library.md` |
| `docs/design` | tokens, `bundle.css`, the Button and IconButton folders, `01-design-system.md`, pending rows | `docs/design/mockups/conversation-first/gen/after_demo/standard.css`, `docs/design/05-pending.md` rows 312, 334 to 336 |
| `apps/web` | the copy of the tokens in `src/theme.css`, two hand-made buttons, forced geometries, uses of removed sizes | `apps/web/README.md`, `.agents/skills/ui/SKILL.md` lines 109 to 124 |
| `.agents/skills/ui` | the component table names the sizes | `.agents/skills/ui/SKILL.md` line 55 |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-standard-button` | The button has 4 px corners, no shadow and the six sizes | 2 |
| `02-library-controls` | The composer, the controls of a conversation, the frame and the analysis follow the standard | 4 |
| `03-floating-pieces` | What floats is flat with a hairline | 1 |
| `04-pages` | No page draws a button of its own or forces a size | 1 |
| `05-guard-and-docs` | Storybook shows the standard, a test keeps it, the documents say it | 3 |

## Design gaps recorded

Rows 334 (tooltips and dialogs not drawn), 335 (the avatar stays round) and 336 (the table of sizes) of `docs/design/05-pending.md`, committed on `feat/ui-standard-buttons` (c6e0eceb) with the feature brief's status and its settled design gaps.

## Open questions

None. The briefing does not end with open questions.
