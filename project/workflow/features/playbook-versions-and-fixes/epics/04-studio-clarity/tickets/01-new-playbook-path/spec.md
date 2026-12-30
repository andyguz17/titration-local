# Ticket 01 · New playbook: the path and the three steps

Feature: `playbook-versions-and-fixes` · Epic: `04-studio-clarity` · Size: M · Depends on: `01-design/01-fold-boards`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (decision 11)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20) and `.agents/skills/ui/SKILL.md`
- The board: `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/proposal/project/Empty-Journey.dc.html` and its folded board in `docs/design/mockups/conversation-first/project/` (ticket `01-design/01-fold-boards` names it). The exact copy, the geometry of the path and the CSS of its motion are in `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/proposal/build.py` (`CSS`, the `.pp-*` rules and keyframes; `STOPS`, `JOURNEY`, `step`)
- `docs/design/modules/12-playbooks/brief.md` (point 20, New playbook) and `docs/modules/12-playbooks/playbook-studio/brief.md` (States, Empty)
- Where the studio's parts live in the library: `packages/ui/src/components/piece-strip/` and `packages/ui/src/components/guide-section/` (component, story, test: follow them); CSS-only motion and reduced motion as the library does them: `packages/ui/src/components/orb/`, `packages/ui/src/components/spinner/spinner.tsx`, `packages/ui/src/styles/styles.css`; the theme's names for the board's `--series-N` and `--ok`: `packages/ui/src/themes/helios.css` (`--chart-N`, `--success`)
- The empty state today: `apps/web/src/pages/conversation/PlaybookPanel.tsx` (`NoPiecesYet`, `PieceBody`), its tests `apps/web/src/shell/ConversationStudio.test.tsx` and `apps/web/src/shell/ConversationStudioPieces.test.tsx` (both look for `No pieces yet`), and the paragraph "The pieces of a playbook" of `apps/web/README.md`

## Requirement

The Page view of the studio, for a playbook that has no piece besides the Guide and no piece chosen in the address, explains what a playbook is and how one is made, in place of `No pieces yet`. It shows, top to bottom, as the board draws them:

1. The eyebrow: `New playbook`, a hairline, `How one is made`.
2. The headline `What you know about a topic, ready for everyone to use` and the sentence `A playbook is a reusable answer to a kind of question. You make it by asking, and the Assistant uses it for anyone at <Organization name> who asks.`
3. The path: one line with five stops, each with a label and a note under it: `You ask` / `an analysis, a report`; `It becomes a piece` / `previewed with your data`; `You answer` / `what only you know`; `You publish` / `one version, installed`; `Everyone asks` / `and gets your answer`. The line fills from the first stop to the last, one segment after another, each stop taking its colour as the line reaches it, a small dot travelling ahead; then it empties and starts again, for ever (the board's 9 s loop). The four segments and the first four stops use series colours of the theme; the last stop is larger and uses the ok colour.
4. Three numbered steps, each a title, a sentence and an example: `01` `Ask for an analysis` · `As in any conversation. It becomes the first piece; reports are added the same way.` · `Which tests are most often still pending at discharge?`; `02` `Answer what only you know` · `The Assistant writes the Guide from the pieces and asks you what it cannot work out.` · `From what share of send-outs should I call it high?`; `03` `Publish` · `From then on the Assistant uses it whenever someone asks a question it answers.` · `Anyone asking about pending tests gets your analysis, read your way`. The examples are text, not controls.

It is one part of `@helios/ui` (its own folder, exported, with a story that shows it in light, in dark and under reduced motion, and a row in the component table of the `ui` skill); the web only places it and gives it the Organization's name.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A playbook started with `New playbook` shows, on the right, every text of points 1, 2 and 4 with the Organization's name in the sentence; `No pieces yet` and `Ask for an analysis in the conversation. It shows here as the first piece.` are nowhere.
2. The path is one image (role `img`) whose accessible name is `How a playbook is made: you ask, it becomes a piece, you answer what only you know, you publish, and everyone who asks gets your answer`, and it holds the five labels and notes of point 3 in order.
3. The path moves with CSS animations only, which never end; no script drives it.
4. With `prefers-reduced-motion: reduce` nothing moves: the line and the five stops are shown filled, and the travelling dot is not shown.
5. In dark the same content shows with the dark theme's colours; no colour is written as a literal.
6. As soon as the draft holds an analysis or a report, the path and the steps are gone and the piece shows; when every piece is removed again they come back.
7. The strip (the Guide and `Add an analysis or a report`), the header and Publish (off) are as before.

## Constraints

- Motion is CSS only (keyframes), no JavaScript timer or animation library; colours and sizes through the theme contract, never hex.
- The copy is the board's, letter for letter; sentence case; no "chat", no "template"; `Organization`, never "tenant".
- No card, no modal, no illustration other than the drawn path; the page keeps the same layout as every other state of the studio.
- The web composes the library part: no custom CSS beyond layout utilities, no hand-written interactive element.
- Rule 20: the tests that assert `No pieces yet` change in this ticket; a new test is written only for what rule 20 lists (none is expected beyond the library part's own story and its reduced-motion and accessible-name test, as the neighbouring parts have).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The header text of the draft (`04-draft-versions`) and what Add does (`02-add-button`).
- Suggestions in the conversation of a new playbook; any change to the Guide piece.
- Changing the design briefs or the boards (ticket `01-design/01-fold-boards`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; no test or README sentence still says `No pieces yet` (`apps/web/README.md`, `packages/ui/README.md` and the `ui` skill's table describe the new part).
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
